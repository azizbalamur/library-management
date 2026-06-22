"""
tests/test_crud.py
------------------
Tüm CRUD işlemlerini kapsayan birim testleri.

Çalıştırma:
    python -m pytest tests/ -v
    veya
    python tests/test_crud.py
"""

import sys
import os
import unittest
import sqlite3
import tempfile

# Proje kökünü yola ekle
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

# Test için geçici veritabanı kullan (gerçek DB'ye dokunmadan)
import database.db as db_module

_original_db_path = db_module.DB_PATH


def _temp_db():
    """Her test için geçici bir .db dosyası döndürür."""
    tmp = tempfile.NamedTemporaryFile(suffix=".db", delete=False)
    tmp.close()
    return tmp.name


class KitapCRUDTest(unittest.TestCase):
    """Kitap tablosu CRUD testleri."""

    def setUp(self):
        self.tmp = _temp_db()
        db_module.DB_PATH = self.tmp
        db_module.initialize_db()

    def tearDown(self):
        db_module.DB_PATH = _original_db_path
        os.unlink(self.tmp)

    # ── CREATE ──────────────────────────────────
    def test_kitap_ekle(self):
        from models.kitap import kitap_ekle, kitap_getir
        yeni_id = kitap_ekle("111-1", "Test Kitabı", "Test Yazar",
                              "Test Yayınevi", 2024, "Roman", 2)
        self.assertIsNotNone(yeni_id)
        kitap = kitap_getir(yeni_id)
        self.assertEqual(kitap["baslik"], "Test Kitabı")
        self.assertEqual(kitap["musait_adet"], 2)

    def test_ayni_isbn_iki_kez_eklenemez(self):
        from models.kitap import kitap_ekle
        kitap_ekle("222-2", "Kitap A", "Yazar A")
        with self.assertRaises(sqlite3.IntegrityError):
            kitap_ekle("222-2", "Kitap B", "Yazar B")

    # ── READ ────────────────────────────────────
    def test_tum_kitaplari_listele(self):
        from models.kitap import kitap_ekle, tum_kitaplari_listele
        baslangic = len(tum_kitaplari_listele())   # örnek verilerle
        kitap_ekle("333-3", "Yeni Kitap", "Yeni Yazar")
        self.assertEqual(len(tum_kitaplari_listele()), baslangic + 1)

    def test_kitap_ara(self):
        from models.kitap import kitap_ekle, kitap_ara
        kitap_ekle("444-4", "Python Programlama", "Ahmet Veli")
        sonuc = kitap_ara("Python")
        self.assertTrue(any(k["baslik"] == "Python Programlama" for k in sonuc))

    # ── UPDATE ──────────────────────────────────
    def test_kitap_guncelle(self):
        from models.kitap import kitap_ekle, kitap_guncelle, kitap_getir
        kid = kitap_ekle("555-5", "Eski Başlık", "Yazar")
        kitap_guncelle(kid, baslik="Yeni Başlık")
        self.assertEqual(kitap_getir(kid)["baslik"], "Yeni Başlık")

    def test_olmayan_kitap_guncellenemez(self):
        from models.kitap import kitap_guncelle
        self.assertFalse(kitap_guncelle(99999, baslik="X"))

    # ── DELETE ──────────────────────────────────
    def test_kitap_sil(self):
        from models.kitap import kitap_ekle, kitap_sil, kitap_getir
        kid = kitap_ekle("666-6", "Silinecek Kitap", "Yazar")
        self.assertTrue(kitap_sil(kid))
        self.assertIsNone(kitap_getir(kid))

    def test_olmayan_kitap_silinemez(self):
        from models.kitap import kitap_sil
        self.assertFalse(kitap_sil(99999))


class UyeCRUDTest(unittest.TestCase):
    """Üye tablosu CRUD testleri."""

    def setUp(self):
        self.tmp = _temp_db()
        db_module.DB_PATH = self.tmp
        db_module.initialize_db()

    def tearDown(self):
        db_module.DB_PATH = _original_db_path
        os.unlink(self.tmp)

    def test_uye_ekle(self):
        from models.uye import uye_ekle, uye_getir
        uid = uye_ekle("Ali", "Veli", "ali@test.com", "05001112233")
        self.assertIsNotNone(uid)
        uye = uye_getir(uid)
        self.assertEqual(uye["email"], "ali@test.com")

    def test_ayni_email_iki_kez_eklenemez(self):
        from models.uye import uye_ekle
        uye_ekle("A", "B", "tekrar@test.com")
        with self.assertRaises(sqlite3.IntegrityError):
            uye_ekle("C", "D", "tekrar@test.com")

    def test_uye_guncelle(self):
        from models.uye import uye_ekle, uye_guncelle, uye_getir
        uid = uye_ekle("Eski", "İsim", "eski@test.com")
        uye_guncelle(uid, ad="Yeni")
        self.assertEqual(uye_getir(uid)["ad"], "Yeni")

    def test_uye_sil(self):
        from models.uye import uye_ekle, uye_sil, uye_getir
        uid = uye_ekle("Silinecek", "Üye", "sil@test.com")
        self.assertTrue(uye_sil(uid))
        self.assertIsNone(uye_getir(uid))

    def test_uye_ara(self):
        from models.uye import uye_ekle, uye_ara
        uye_ekle("Zeynep", "Kılıç", "zeynep@test.com")
        sonuc = uye_ara("Zeynep")
        self.assertTrue(any(u["ad"] == "Zeynep" for u in sonuc))


class OduncCRUDTest(unittest.TestCase):
    """Ödünç alma/iade testleri."""

    def setUp(self):
        self.tmp = _temp_db()
        db_module.DB_PATH = self.tmp
        db_module.initialize_db()
        # Test için kitap ve üye oluştur
        from models.kitap import kitap_ekle
        from models.uye   import uye_ekle
        self.kitap_id = kitap_ekle("999-9", "Test Kitap", "Test Yazar", adet=2)
        self.uye_id   = uye_ekle("Test", "Üye", "test@odunc.com")

    def tearDown(self):
        db_module.DB_PATH = _original_db_path
        os.unlink(self.tmp)

    def test_odunc_ver(self):
        from models.odunc import odunc_ver
        sonuc = odunc_ver(self.kitap_id, self.uye_id)
        self.assertTrue(sonuc["basari"])

    def test_musait_adet_azalir(self):
        from models.odunc import odunc_ver
        from models.kitap import kitap_getir
        odunc_ver(self.kitap_id, self.uye_id)
        self.assertEqual(kitap_getir(self.kitap_id)["musait_adet"], 1)

    def test_iade_al(self):
        from models.odunc import odunc_ver, iade_al
        sonuc  = odunc_ver(self.kitap_id, self.uye_id)
        kayit_id = sonuc["id"]
        iade   = iade_al(kayit_id)
        self.assertTrue(iade["basari"])

    def test_musait_adet_geri_artar(self):
        from models.odunc import odunc_ver, iade_al
        from models.kitap import kitap_getir
        sonuc = odunc_ver(self.kitap_id, self.uye_id)
        iade_al(sonuc["id"])
        self.assertEqual(kitap_getir(self.kitap_id)["musait_adet"], 2)

    def test_musait_yoksa_odunc_verilemez(self):
        from models.odunc import odunc_ver
        from models.uye   import uye_ekle
        uid2 = uye_ekle("İkinci", "Üye", "ikinci@test.com")
        uid3 = uye_ekle("Üçüncü", "Üye", "ucuncu@test.com")
        odunc_ver(self.kitap_id, self.uye_id)
        odunc_ver(self.kitap_id, uid2)
        sonuc = odunc_ver(self.kitap_id, uid3)   # adet=2, ikisi de verildi
        self.assertFalse(sonuc["basari"])

    def test_ayni_kayit_iki_kez_iade_edilemez(self):
        from models.odunc import odunc_ver, iade_al
        sonuc = odunc_ver(self.kitap_id, self.uye_id)
        iade_al(sonuc["id"])
        tekrar = iade_al(sonuc["id"])
        self.assertFalse(tekrar["basari"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
