"""
models/odunc.py
---------------
Ödünç alma/iade işlemleri ve ilgili CRUD sorguları.
"""

from datetime import date, timedelta
from database.db import get_connection
from models.kitap import musait_adedi_guncelle, kitap_getir


# Standart ödünç süresi (gün)
ODUNC_SURESI_GUN = 14


# ──────────────────────────────────────────────
# CREATE  — Kitap Ödünç Ver
# ──────────────────────────────────────────────
def odunc_ver(kitap_id: int, uye_id: int, sure_gun: int = ODUNC_SURESI_GUN) -> dict:
    """
    Üyeye kitap ödünç verir.
    Döndürür: {"basari": True/False, "mesaj": "...", "id": kayit_id}
    """
    kitap = kitap_getir(kitap_id)
    if not kitap:
        return {"basari": False, "mesaj": "Kitap bulunamadı."}
    if kitap["musait_adet"] <= 0:
        return {"basari": False, "mesaj": "Kitabın mevcut kopyası yok."}

    bugun         = date.today()
    beklenen_iade = bugun + timedelta(days=sure_gun)

    sql = """
        INSERT INTO odunc_kayitlari (kitap_id, uye_id, odunc_tarihi, beklenen_iade, durum)
        VALUES (?, ?, ?, ?, 'aktif')
    """
    conn = get_connection()
    try:
        cur = conn.execute(sql, (kitap_id, uye_id, bugun, beklenen_iade))
        conn.commit()
        musait_adedi_guncelle(kitap_id, -1)     # mevcut adedi 1 azalt
        return {
            "basari": True,
            "mesaj": f"Kitap ödünç verildi. İade tarihi: {beklenen_iade}",
            "id": cur.lastrowid
        }
    finally:
        conn.close()


# ──────────────────────────────────────────────
# UPDATE  — Kitap İade Al
# ──────────────────────────────────────────────
def iade_al(kayit_id: int) -> dict:
    """
    Ödünç kaydını 'iade_edildi' olarak işaretler.
    Döndürür: {"basari": True/False, "mesaj": "..."}
    """
    conn = get_connection()
    try:
        kayit = conn.execute(
            "SELECT * FROM odunc_kayitlari WHERE id = ?", (kayit_id,)
        ).fetchone()

        if not kayit:
            return {"basari": False, "mesaj": "Kayıt bulunamadı."}
        if kayit["durum"] == "iade_edildi":
            return {"basari": False, "mesaj": "Bu kitap zaten iade edilmiş."}

        conn.execute(
            "UPDATE odunc_kayitlari SET iade_tarihi=?, durum='iade_edildi' WHERE id=?",
            (date.today(), kayit_id)
        )
        conn.commit()
        musait_adedi_guncelle(kayit["kitap_id"], +1)    # mevcut adedi 1 artır
        return {"basari": True, "mesaj": "Kitap başarıyla iade alındı."}
    finally:
        conn.close()


# ──────────────────────────────────────────────
# READ
# ──────────────────────────────────────────────
def aktif_oduncler() -> list:
    """Henüz iade edilmemiş tüm ödünç kayıtlarını döndürür."""
    sql = """
        SELECT ok.id, k.baslik, k.isbn,
               u.ad || ' ' || u.soyad AS uye_adi,
               ok.odunc_tarihi, ok.beklenen_iade, ok.durum
        FROM odunc_kayitlari ok
        JOIN kitaplar k ON k.id = ok.kitap_id
        JOIN uyeler   u ON u.id = ok.uye_id
        WHERE ok.durum != 'iade_edildi'
        ORDER BY ok.beklenen_iade
    """
    conn = get_connection()
    try:
        return conn.execute(sql).fetchall()
    finally:
        conn.close()


def tum_odunc_gecmisi() -> list:
    """Tüm ödünç geçmişini döndürür (iade edilenler dahil)."""
    sql = """
        SELECT ok.id, k.baslik,
               u.ad || ' ' || u.soyad AS uye_adi,
               ok.odunc_tarihi, ok.beklenen_iade, ok.iade_tarihi, ok.durum
        FROM odunc_kayitlari ok
        JOIN kitaplar k ON k.id = ok.kitap_id
        JOIN uyeler   u ON u.id = ok.uye_id
        ORDER BY ok.odunc_tarihi DESC
    """
    conn = get_connection()
    try:
        return conn.execute(sql).fetchall()
    finally:
        conn.close()


def geciken_oduncler() -> list:
    """Beklenen iade tarihi geçmiş, henüz iade edilmemiş kayıtları günceller ve döndürür."""
    bugun = date.today().isoformat()
    # Durum alanını güncelle
    conn = get_connection()
    try:
        conn.execute(
            """UPDATE odunc_kayitlari
               SET durum = 'gecikmiş'
               WHERE durum = 'aktif' AND beklenen_iade < ?""",
            (bugun,)
        )
        conn.commit()
        sql = """
            SELECT ok.id, k.baslik,
                   u.ad || ' ' || u.soyad AS uye_adi,
                   ok.odunc_tarihi, ok.beklenen_iade
            FROM odunc_kayitlari ok
            JOIN kitaplar k ON k.id = ok.kitap_id
            JOIN uyeler   u ON u.id = ok.uye_id
            WHERE ok.durum = 'gecikmiş'
            ORDER BY ok.beklenen_iade
        """
        return conn.execute(sql).fetchall()
    finally:
        conn.close()


# ──────────────────────────────────────────────
# DELETE
# ──────────────────────────────────────────────
def odunc_kaydini_sil(kayit_id: int) -> bool:
    """Ödünç kaydını veritabanından tamamen siler (sadece yönetici kullanımı)."""
    conn = get_connection()
    try:
        cur = conn.execute("DELETE FROM odunc_kayitlari WHERE id = ?", (kayit_id,))
        conn.commit()
        return cur.rowcount > 0
    finally:
        conn.close()
