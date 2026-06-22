"""
models/kitap.py
---------------
Kitap tablosu için tüm CRUD işlemleri.
"""

from database.db import get_connection


# ──────────────────────────────────────────────
# CREATE
# ──────────────────────────────────────────────
def kitap_ekle(isbn: str, baslik: str, yazar: str,
               yayinevi: str = "", yil: int = None,
               tur: str = "", adet: int = 1) -> int:
    """
    Yeni kitap ekler.
    Döndürür: eklenen satırın id'si
    """
    sql = """
        INSERT INTO kitaplar (isbn, baslik, yazar, yayinevi, yil, tur, adet, musait_adet)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """
    conn = get_connection()
    try:
        cur = conn.execute(sql, (isbn, baslik, yazar, yayinevi, yil, tur, adet, adet))
        conn.commit()
        return cur.lastrowid
    finally:
        conn.close()


# ──────────────────────────────────────────────
# READ
# ──────────────────────────────────────────────
def tum_kitaplari_listele() -> list:
    """Tüm kitapları döndürür."""
    conn = get_connection()
    try:
        return conn.execute("SELECT * FROM kitaplar ORDER BY baslik").fetchall()
    finally:
        conn.close()


def kitap_ara(arama: str) -> list:
    """Başlık veya yazar adına göre arama yapar (büyük/küçük harf duyarsız)."""
    sql = """
        SELECT * FROM kitaplar
        WHERE baslik LIKE ? OR yazar LIKE ? OR isbn LIKE ?
        ORDER BY baslik
    """
    terim = f"%{arama}%"
    conn = get_connection()
    try:
        return conn.execute(sql, (terim, terim, terim)).fetchall()
    finally:
        conn.close()


def kitap_getir(kitap_id: int):
    """ID'ye göre tek kitap döndürür; bulunamazsa None."""
    conn = get_connection()
    try:
        return conn.execute("SELECT * FROM kitaplar WHERE id = ?", (kitap_id,)).fetchone()
    finally:
        conn.close()


# ──────────────────────────────────────────────
# UPDATE
# ──────────────────────────────────────────────
def kitap_guncelle(kitap_id: int, baslik: str = None, yazar: str = None,
                   yayinevi: str = None, yil: int = None,
                   tur: str = None, adet: int = None) -> bool:
    """
    Verilen alanları günceller (None olanlar değişmez).
    Döndürür: True = başarılı, False = kitap bulunamadı
    """
    mevcut = kitap_getir(kitap_id)
    if not mevcut:
        return False

    # Güncellenmeyenler mevcut değeri korur
    yeni_baslik   = baslik   or mevcut["baslik"]
    yeni_yazar    = yazar    or mevcut["yazar"]
    yeni_yayinevi = yayinevi or mevcut["yayinevi"]
    yeni_yil      = yil      or mevcut["yil"]
    yeni_tur      = tur      or mevcut["tur"]

    if adet is not None:
        fark = adet - mevcut["adet"]
        yeni_musait = max(0, mevcut["musait_adet"] + fark)
    else:
        adet = mevcut["adet"]
        yeni_musait = mevcut["musait_adet"]

    sql = """
        UPDATE kitaplar
        SET baslik=?, yazar=?, yayinevi=?, yil=?, tur=?, adet=?, musait_adet=?
        WHERE id=?
    """
    conn = get_connection()
    try:
        conn.execute(sql, (yeni_baslik, yeni_yazar, yeni_yayinevi,
                           yeni_yil, yeni_tur, adet, yeni_musait, kitap_id))
        conn.commit()
        return True
    finally:
        conn.close()


# ──────────────────────────────────────────────
# DELETE
# ──────────────────────────────────────────────
def kitap_sil(kitap_id: int) -> bool:
    """
    Kitabı siler.
    Aktif ödünç kaydı varsa SQLite RESTRICT ile hata fırlatır.
    """
    conn = get_connection()
    try:
        cur = conn.execute("DELETE FROM kitaplar WHERE id = ?", (kitap_id,))
        conn.commit()
        return cur.rowcount > 0
    finally:
        conn.close()


# ──────────────────────────────────────────────
# YARDIMCI (iç kullanım)
# ──────────────────────────────────────────────
def musait_adedi_guncelle(kitap_id: int, delta: int):
    """
    Mevcut adedi delta kadar artırır veya azaltır.
    Ödünç verme/iade işlemlerinde çağrılır.
    """
    conn = get_connection()
    try:
        conn.execute(
            "UPDATE kitaplar SET musait_adet = musait_adet + ? WHERE id = ?",
            (delta, kitap_id)
        )
        conn.commit()
    finally:
        conn.close()
