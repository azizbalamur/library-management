"""
cli/komutlar.py
---------------
Her menü seçeneğini karşılayan işleyici (handler) fonksiyonlar.
Kullanıcı girdilerini alır, model fonksiyonlarını çağırır,
sonuçları cli/gorunum.py aracılığıyla ekrana yazar.
"""

import sqlite3
from models import kitap as KitapModel
from models import uye   as UyeModel
from models import odunc as OduncModel
from cli   import gorunum as G


# ════════════════════════════════════════════════════════════
# KİTAP KOMUTLARI
# ════════════════════════════════════════════════════════════

def kitap_ekle():
    G.baslik_bas("📖  Yeni Kitap Ekle")
    isbn     = G.giris_al("ISBN (zorunlu)")
    baslik   = G.giris_al("Başlık (zorunlu)")
    yazar    = G.giris_al("Yazar (zorunlu)")
    yayinevi = G.giris_al("Yayınevi", zorunlu=False)
    yil      = G.sayi_giris("Yayın Yılı", zorunlu=False)
    tur      = G.giris_al("Tür (Roman, Teknik …)", zorunlu=False)
    adet     = G.sayi_giris("Adet (varsayılan 1)", zorunlu=False) or 1

    try:
        yeni_id = KitapModel.kitap_ekle(isbn, baslik, yazar, yayinevi, yil, tur, adet)
        G.basari(f"Kitap eklendi! (ID: {yeni_id})")
    except sqlite3.IntegrityError:
        G.hata("Bu ISBN zaten kayıtlı.")


def kitap_listele():
    G.baslik_bas("📖  Tüm Kitaplar")
    kitaplar = KitapModel.tum_kitaplari_listele()
    G.kitap_tablosu(kitaplar)
    G.bilgi(f"Toplam {len(kitaplar)} kitap.")


def kitap_ara():
    G.baslik_bas("🔍  Kitap Ara")
    arama = G.giris_al("Başlık / Yazar / ISBN")
    sonuclar = KitapModel.kitap_ara(arama)
    G.kitap_tablosu(sonuclar)
    G.bilgi(f"{len(sonuclar)} sonuç bulundu.")


def kitap_guncelle():
    G.baslik_bas("✏️   Kitap Güncelle")
    kitap_id = G.sayi_giris("Güncellenecek kitabın ID'si")
    mevcut   = KitapModel.kitap_getir(kitap_id)
    if not mevcut:
        G.hata("Kitap bulunamadı.")
        return

    G.bilgi(f"Mevcut: {mevcut['baslik']} / {mevcut['yazar']}")
    G.bilgi("Değiştirmeyeceğiniz alanları boş bırakın.")

    baslik   = G.giris_al("Yeni Başlık", zorunlu=False)
    yazar    = G.giris_al("Yeni Yazar",  zorunlu=False)
    yayinevi = G.giris_al("Yeni Yayınevi", zorunlu=False)
    yil      = G.sayi_giris("Yeni Yıl",  zorunlu=False)
    tur      = G.giris_al("Yeni Tür",    zorunlu=False)
    adet     = G.sayi_giris("Yeni Adet", zorunlu=False)

    if KitapModel.kitap_guncelle(kitap_id, baslik, yazar, yayinevi, yil, tur, adet):
        G.basari("Kitap güncellendi.")
    else:
        G.hata("Güncelleme başarısız.")


def kitap_sil():
    G.baslik_bas("🗑️   Kitap Sil")
    kitap_id = G.sayi_giris("Silinecek kitabın ID'si")
    mevcut   = KitapModel.kitap_getir(kitap_id)
    if not mevcut:
        G.hata("Kitap bulunamadı.")
        return

    onay = input(f"  '{mevcut['baslik']}' silinsin mi? (e/H): ").strip().lower()
    if onay != "e":
        G.bilgi("İşlem iptal edildi.")
        return
    try:
        if KitapModel.kitap_sil(kitap_id):
            G.basari("Kitap silindi.")
        else:
            G.hata("Silme işlemi başarısız.")
    except sqlite3.IntegrityError:
        G.hata("Bu kitabın aktif ödünç kaydı var; önce iade alın.")


# ════════════════════════════════════════════════════════════
# ÜYE KOMUTLARI
# ════════════════════════════════════════════════════════════

def uye_ekle():
    G.baslik_bas("👤  Yeni Üye Ekle")
    ad          = G.giris_al("Ad (zorunlu)")
    soyad       = G.giris_al("Soyad (zorunlu)")
    email       = G.giris_al("E-posta (zorunlu)")
    telefon     = G.giris_al("Telefon", zorunlu=False)
    adres       = G.giris_al("Adres",   zorunlu=False)
    print("  Üyelik Türü: [1] standart  [2] premium")
    tercih      = input("  Seçim (varsayılan 1): ").strip()
    uyelik_turu = "premium" if tercih == "2" else "standart"

    try:
        yeni_id = UyeModel.uye_ekle(ad, soyad, email, telefon, adres, uyelik_turu)
        G.basari(f"Üye eklendi! (ID: {yeni_id})")
    except sqlite3.IntegrityError:
        G.hata("Bu e-posta adresi zaten kayıtlı.")


def uye_listele():
    G.baslik_bas("👤  Tüm Üyeler")
    uyeler = UyeModel.tum_uyeleri_listele()
    G.uye_tablosu(uyeler)
    G.bilgi(f"Toplam {len(uyeler)} üye.")


def uye_ara():
    G.baslik_bas("🔍  Üye Ara")
    arama    = G.giris_al("Ad / Soyad / E-posta")
    sonuclar = UyeModel.uye_ara(arama)
    G.uye_tablosu(sonuclar)
    G.bilgi(f"{len(sonuclar)} sonuç bulundu.")


def uye_guncelle():
    G.baslik_bas("✏️   Üye Güncelle")
    uye_id = G.sayi_giris("Güncellenecek üyenin ID'si")
    mevcut = UyeModel.uye_getir(uye_id)
    if not mevcut:
        G.hata("Üye bulunamadı.")
        return

    G.bilgi(f"Mevcut: {mevcut['ad']} {mevcut['soyad']} / {mevcut['email']}")
    G.bilgi("Değiştirmeyeceğiniz alanları boş bırakın.")

    ad      = G.giris_al("Yeni Ad",      zorunlu=False)
    soyad   = G.giris_al("Yeni Soyad",   zorunlu=False)
    email   = G.giris_al("Yeni E-posta", zorunlu=False)
    telefon = G.giris_al("Yeni Telefon", zorunlu=False)
    adres   = G.giris_al("Yeni Adres",   zorunlu=False)

    if UyeModel.uye_guncelle(uye_id, ad, soyad, email, telefon, adres):
        G.basari("Üye güncellendi.")
    else:
        G.hata("Güncelleme başarısız.")


def uye_sil():
    G.baslik_bas("🗑️   Üye Sil")
    uye_id = G.sayi_giris("Silinecek üyenin ID'si")
    mevcut = UyeModel.uye_getir(uye_id)
    if not mevcut:
        G.hata("Üye bulunamadı.")
        return

    onay = input(f"  '{mevcut['ad']} {mevcut['soyad']}' silinsin mi? (e/H): ").strip().lower()
    if onay != "e":
        G.bilgi("İşlem iptal edildi.")
        return
    try:
        if UyeModel.uye_sil(uye_id):
            G.basari("Üye silindi.")
        else:
            G.hata("Silme başarısız.")
    except sqlite3.IntegrityError:
        G.hata("Bu üyenin aktif ödünç kaydı var; önce iade alın.")


# ════════════════════════════════════════════════════════════
# ÖDÜNÇ / İADE KOMUTLARI
# ════════════════════════════════════════════════════════════

def odunc_ver():
    G.baslik_bas("📤  Kitap Ödünç Ver")
    kitap_id = G.sayi_giris("Kitap ID")
    uye_id   = G.sayi_giris("Üye ID")
    sure     = G.sayi_giris("Ödünç süresi (gün, varsayılan 14)", zorunlu=False) or 14

    sonuc = OduncModel.odunc_ver(kitap_id, uye_id, sure)
    if sonuc["basari"]:
        G.basari(sonuc["mesaj"])
    else:
        G.hata(sonuc["mesaj"])


def iade_al():
    G.baslik_bas("📥  Kitap İade Al")

    # Aktif ödünçleri göster ki kullanıcı ID seçebilsin
    aktif = OduncModel.aktif_oduncler()
    G.odunc_tablosu(aktif)

    kayit_id = G.sayi_giris("İade edilecek ödünç kaydı ID'si")
    sonuc    = OduncModel.iade_al(kayit_id)
    if sonuc["basari"]:
        G.basari(sonuc["mesaj"])
    else:
        G.hata(sonuc["mesaj"])


def aktif_oduncler_listele():
    G.baslik_bas("📋  Aktif Ödünç Kayıtları")
    kayitlar = OduncModel.aktif_oduncler()
    G.odunc_tablosu(kayitlar)
    G.bilgi(f"Toplam {len(kayitlar)} aktif ödünç.")


def odunc_gecmisi():
    G.baslik_bas("📋  Tüm Ödünç Geçmişi")
    kayitlar = OduncModel.tum_odunc_gecmisi()
    G.odunc_tablosu(kayitlar)
    G.bilgi(f"Toplam {len(kayitlar)} kayıt.")


# ════════════════════════════════════════════════════════════
# RAPOR KOMUTLARI
# ════════════════════════════════════════════════════════════

def gecikmiş_raporu():
    G.baslik_bas("⏰  Gecikmiş Kitaplar")
    kayitlar = OduncModel.geciken_oduncler()
    G.odunc_tablosu(kayitlar)
    if kayitlar:
        G.uyari(f"{len(kayitlar)} gecikmeli ödünç bulundu!")
    else:
        G.basari("Gecikmiş ödünç yok.")


def musait_raporu():
    G.baslik_bas("📊  Müsait Kitap Raporu")
    kitaplar = KitapModel.tum_kitaplari_listele()
    G.kitap_tablosu(kitaplar)
    musait = sum(1 for k in kitaplar if k["musait_adet"] > 0)
    G.bilgi(f"Toplam {len(kitaplar)} kitap türü, {musait} tanesi müsait.")
