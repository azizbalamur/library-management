# 📚 Kütüphane Yönetim Sistemi

Python ve SQLite3 ile geliştirilmiş komut satırı tabanlı kütüphane yönetim uygulaması.

---

## 🗂️ Proje Yapısı

```
library_management/
├── main.py                   # Uygulama giriş noktası
├── library.db                # SQLite veritabanı (otomatik oluşturulur)
├── database/
│   ├── db.py                 # Bağlantı yönetimi & başlatma
│   └── schema.sql            # Tablo tanımları + örnek veriler
├── models/
│   ├── kitap.py              # Kitap CRUD işlemleri
│   ├── uye.py                # Üye CRUD işlemleri
│   └── odunc.py              # Ödünç alma/iade işlemleri
├── cli/
│   ├── gorunum.py            # Menüler ve tablo gösterimi
│   └── komutlar.py           # Kullanıcı girişi & iş mantığı
└── tests/
    └── test_crud.py          # Birim testleri
```

---

## ⚙️ Kurulum ve Çalıştırma

### Gereksinimler
- Python 3.8 veya üzeri
- Ek kütüphane **gerektirmez** (yalnızca standart kütüphane kullanılır)

### Çalıştırma

```bash
# 1. Projeyi klonlayın
git clone https://github.com/KULLANICI_ADINIZ/library-management.git
cd library-management

# 2. Uygulamayı başlatın
python main.py
```

İlk çalıştırmada `library.db` otomatik oluşturulur ve örnek veriler eklenir.

### Testleri Çalıştırma

```bash
# Yerleşik unittest ile
python tests/test_crud.py

# pytest yüklüyse (daha renkli çıktı)
pip install pytest
python -m pytest tests/ -v
```

---

## 🗄️ Veritabanı Şeması

### `kitaplar`
| Kolon | Tür | Açıklama |
|---|---|---|
| id | INTEGER PK | Otomatik artan |
| isbn | TEXT UNIQUE | Uluslararası kitap numarası |
| baslik | TEXT | Kitap başlığı |
| yazar | TEXT | Yazar adı |
| yayinevi | TEXT | Yayınevi adı |
| yil | INTEGER | Yayın yılı |
| tur | TEXT | Kitap türü |
| adet | INTEGER | Toplam adet |
| musait_adet | INTEGER | Ödünç verilebilir adet |

### `uyeler`
| Kolon | Tür | Açıklama |
|---|---|---|
| id | INTEGER PK | Otomatik artan |
| ad / soyad | TEXT | Üye adı |
| email | TEXT UNIQUE | E-posta (benzersiz) |
| telefon | TEXT | Telefon numarası |
| uyelik_turu | TEXT | `standart` veya `premium` |

### `odunc_kayitlari`
| Kolon | Tür | Açıklama |
|---|---|---|
| id | INTEGER PK | Otomatik artan |
| kitap_id | FK → kitaplar | Hangi kitap |
| uye_id | FK → uyeler | Hangi üye |
| odunc_tarihi | DATE | Ödünç alınan tarih |
| beklenen_iade | DATE | İade edilmesi gereken tarih |
| iade_tarihi | DATE | Gerçek iade tarihi (NULL = henüz iade yok) |
| durum | TEXT | `aktif` / `iade_edildi` / `gecikmiş` |

---

## ✨ Özellikler

| Modül | İşlemler |
|---|---|
| Kitaplar | Ekle, Listele, Ara (başlık/yazar/ISBN), Güncelle, Sil |
| Üyeler | Ekle, Listele, Ara (ad/soyad/email), Güncelle, Sil |
| Ödünç/İade | Kitap ödünç ver, İade al, Aktif ödünçleri görüntüle, Geçmiş |
| Raporlar | Gecikmiş kitaplar, Müsait kitap sayıları |

---

## 🔧 Teknik Detaylar

- **Dil:** Python 3.x
- **Veritabanı:** SQLite3 (standart kütüphane)
- **Yabancı anahtar:** `PRAGMA foreign_keys = ON` ile aktif
- **Kısıtlar:** Aktif ödünç kaydı olan kitap/üye silinemiyor (RESTRICT)
- **Testler:** `unittest` (standart kütüphane), geçici DB ile izole testler

---

## 👨‍💻 Geliştirici

Bu proje bir veritabanı yönetim sistemi dersi ödevi olarak geliştirilmiştir.
