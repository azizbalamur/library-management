"""
models/uye.py
-------------
Üye tablosu için tüm CRUD işlemleri.
"""

from database.db import get_connection


# ──────────────────────────────────────────────
# CREATE
# ──────────────────────────────────────────────
def uye_ekle(ad: str, soyad: str, email: str,
             telefon: str = "", adres: str = "",
             uyelik_turu: str = "standart") -> int:
    """
    Yeni üye ekler.
    Döndürür: eklenen satırın id'si
    """
    sql = """
        INSERT INTO uyeler (ad, soyad, email, telefon, adres, uyelik_turu)
        VALUES (?, ?, ?, ?, ?, ?)
    """
    conn = get_connection()
    try:
        cur = conn.execute(sql, (ad, soyad, email, telefon, adres, uyelik_turu))
        conn.commit()
        return cur.lastrowid
    finally:
        conn.close()


# ──────────────────────────────────────────────
# READ
# ──────────────────────────────────────────────
def tum_uyeleri_listele() -> list:
    """Tüm üyeleri döndürür."""
    conn = get_connection()
    try:
        return conn.execute("SELECT * FROM uyeler ORDER BY soyad, ad").fetchall()
    finally:
        conn.close()


def uye_ara(arama: str) -> list:
    """Ad, soyad veya e-posta üzerinden üye arar."""
    terim = f"%{arama}%"
    sql = """
        SELECT * FROM uyeler
        WHERE ad LIKE ? OR soyad LIKE ? OR email LIKE ?
        ORDER BY soyad
    """
    conn = get_connection()
    try:
        return conn.execute(sql, (terim, terim, terim)).fetchall()
    finally:
        conn.close()


def uye_getir(uye_id: int):
    """ID'ye göre tek üye döndürür; bulunamazsa None."""
    conn = get_connection()
    try:
        return conn.execute("SELECT * FROM uyeler WHERE id = ?", (uye_id,)).fetchone()
    finally:
        conn.close()


# ──────────────────────────────────────────────
# UPDATE
# ──────────────────────────────────────────────
def uye_guncelle(uye_id: int, ad: str = None, soyad: str = None,
                 email: str = None, telefon: str = None,
                 adres: str = None, uyelik_turu: str = None) -> bool:
    """Verilen alanları günceller. Döndürür: True = başarılı."""
    mevcut = uye_getir(uye_id)
    if not mevcut:
        return False

    sql = """
        UPDATE uyeler
        SET ad=?, soyad=?, email=?, telefon=?, adres=?, uyelik_turu=?
        WHERE id=?
    """
    conn = get_connection()
    try:
        conn.execute(sql, (
            ad          or mevcut["ad"],
            soyad       or mevcut["soyad"],
            email       or mevcut["email"],
            telefon     or mevcut["telefon"],
            adres       or mevcut["adres"],
            uyelik_turu or mevcut["uyelik_turu"],
            uye_id
        ))
        conn.commit()
        return True
    finally:
        conn.close()


# ──────────────────────────────────────────────
# DELETE
# ──────────────────────────────────────────────
def uye_sil(uye_id: int) -> bool:
    """
    Üyeyi siler.
    Aktif ödünç kaydı varsa RESTRICT ile hata fırlatır.
    """
    conn = get_connection()
    try:
        cur = conn.execute("DELETE FROM uyeler WHERE id = ?", (uye_id,))
        conn.commit()
        return cur.rowcount > 0
    finally:
        conn.close()
