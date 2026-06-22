"""
database/db.py
--------------
Veritabanı bağlantısını yöneten modül.
SQLite3 kullanılır; uygulama her çalıştığında şema otomatik oluşturulur.
"""

import sqlite3
import os

# Proje kök dizininde library.db dosyası oluşturulur
DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "library.db")
SCHEMA_PATH = os.path.join(os.path.dirname(__file__), "schema.sql")


def get_connection() -> sqlite3.Connection:
    """
    SQLite veritabanına bağlantı döndürür.
    - row_factory sayesinde sonuçlar sözlük gibi erişilebilir.
    - foreign_keys pragma'sı CASCADE/RESTRICT ilişkilerini aktif eder.
    """
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row          # kolon adıyla erişim: row["baslik"]
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def initialize_db():
    """
    Şema dosyasını okuyarak tabloları ve örnek verileri oluşturur.
    Tablolar zaten varsa (IF NOT EXISTS) dokunmaz.
    """
    with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
        schema = f.read()

    conn = get_connection()
    try:
        conn.executescript(schema)
        conn.commit()
        print("✅  Veritabanı hazır:", DB_PATH)
    finally:
        conn.close()
