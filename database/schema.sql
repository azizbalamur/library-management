-- ============================================================
-- Kütüphane Yönetim Sistemi - Veritabanı Şeması
-- ============================================================

-- Kitaplar Tablosu
CREATE TABLE IF NOT EXISTS kitaplar (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    isbn        TEXT UNIQUE NOT NULL,
    baslik      TEXT NOT NULL,
    yazar       TEXT NOT NULL,
    yayinevi    TEXT,
    yil         INTEGER,
    tur         TEXT,
    adet        INTEGER NOT NULL DEFAULT 1,
    musait_adet INTEGER NOT NULL DEFAULT 1,
    created_at  DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Üyeler Tablosu
CREATE TABLE IF NOT EXISTS uyeler (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    ad          TEXT NOT NULL,
    soyad       TEXT NOT NULL,
    email       TEXT UNIQUE NOT NULL,
    telefon     TEXT,
    adres       TEXT,
    uyelik_turu TEXT DEFAULT 'standart',   -- 'standart' veya 'premium'
    created_at  DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Ödünç Alma Kayıtları Tablosu
CREATE TABLE IF NOT EXISTS odunc_kayitlari (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    kitap_id        INTEGER NOT NULL,
    uye_id          INTEGER NOT NULL,
    odunc_tarihi    DATE NOT NULL DEFAULT (DATE('now')),
    iade_tarihi     DATE,                  -- NULL = henüz iade edilmedi
    beklenen_iade   DATE NOT NULL,
    durum           TEXT DEFAULT 'aktif',  -- 'aktif', 'iade_edildi', 'gecikmiş'
    created_at      DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (kitap_id) REFERENCES kitaplar(id) ON DELETE RESTRICT,
    FOREIGN KEY (uye_id)   REFERENCES uyeler(id)   ON DELETE RESTRICT
);

-- ============================================================
-- Örnek Veriler
-- ============================================================

INSERT OR IGNORE INTO kitaplar (isbn, baslik, yazar, yayinevi, yil, tur, adet, musait_adet) VALUES
('978-975-10-3036-3', 'Suç ve Ceza',           'Fyodor Dostoyevski', 'İş Bankası',     1866, 'Roman',    3, 3),
('978-975-08-1234-5', 'Simyacı',                'Paulo Coelho',       'Can Yayınları',  1988, 'Roman',    2, 2),
('978-975-07-9876-1', 'İnce Memed',             'Yaşar Kemal',        'YKY',            1955, 'Roman',    4, 4),
('978-975-11-2222-2', 'Şeker Portakalı',        'José Mauro',         'Doğan Kitap',    1968, 'Roman',    2, 2),
('978-975-12-3333-3', 'Python ile Programlama', 'Ahmet Yılmaz',       'Pusula',         2022, 'Teknik',   1, 1),
('978-975-13-4444-4', 'Dune',                   'Frank Herbert',      'İthaki',         1965, 'Bilim Kurgu', 3, 3);

INSERT OR IGNORE INTO uyeler (ad, soyad, email, telefon, uyelik_turu) VALUES
('Ayşe',   'Kaya',    'ayse.kaya@email.com',    '05301112233', 'standart'),
('Mehmet', 'Demir',   'mehmet.demir@email.com', '05422223344', 'premium'),
('Fatma',  'Çelik',   'fatma.celik@email.com',  '05533334455', 'standart'),
('Ali',    'Şahin',   'ali.sahin@email.com',     '05644445566', 'standart');
