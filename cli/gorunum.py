"""
cli/gorunum.py
--------------
Terminale biçimli çıktı basan yardımcı fonksiyonlar.
Tüm menü ve tablo işlemleri burada toplanmıştır.
"""

from datetime import date


# ─── Renk/stil kodları (ANSI) ───────────────────────────────
KIRMIZI  = "\033[91m"
YESIL    = "\033[92m"
SARI     = "\033[93m"
MAVI     = "\033[94m"
CYAN     = "\033[96m"
KALIN    = "\033[1m"
SIFIRLA  = "\033[0m"


def baslik_bas(metin: str):
    """Renkli büyük başlık basar."""
    print(f"\n{MAVI}{KALIN}{'═'*55}{SIFIRLA}")
    print(f"{MAVI}{KALIN}  {metin}{SIFIRLA}")
    print(f"{MAVI}{KALIN}{'═'*55}{SIFIRLA}")


def basari(metin: str):
    print(f"{YESIL}✅  {metin}{SIFIRLA}")


def hata(metin: str):
    print(f"{KIRMIZI}❌  {metin}{SIFIRLA}")


def uyari(metin: str):
    print(f"{SARI}⚠️   {metin}{SIFIRLA}")


def bilgi(metin: str):
    print(f"{CYAN}ℹ️   {metin}{SIFIRLA}")


# ─── Ana Menü ───────────────────────────────────────────────
def ana_menu():
    baslik_bas("📚  KÜTÜPHANE YÖNETİM SİSTEMİ")
    print(f"  {KALIN}[1]{SIFIRLA} Kitap İşlemleri")
    print(f"  {KALIN}[2]{SIFIRLA} Üye İşlemleri")
    print(f"  {KALIN}[3]{SIFIRLA} Ödünç Alma / İade")
    print(f"  {KALIN}[4]{SIFIRLA} Raporlar")
    print(f"  {KALIN}[0]{SIFIRLA} Çıkış")
    print()


def kitap_menu():
    baslik_bas("📖  KİTAP İŞLEMLERİ")
    print(f"  {KALIN}[1]{SIFIRLA} Kitap Ekle")
    print(f"  {KALIN}[2]{SIFIRLA} Tüm Kitapları Listele")
    print(f"  {KALIN}[3]{SIFIRLA} Kitap Ara")
    print(f"  {KALIN}[4]{SIFIRLA} Kitap Güncelle")
    print(f"  {KALIN}[5]{SIFIRLA} Kitap Sil")
    print(f"  {KALIN}[0]{SIFIRLA} Geri")
    print()


def uye_menu():
    baslik_bas("👤  ÜYE İŞLEMLERİ")
    print(f"  {KALIN}[1]{SIFIRLA} Üye Ekle")
    print(f"  {KALIN}[2]{SIFIRLA} Tüm Üyeleri Listele")
    print(f"  {KALIN}[3]{SIFIRLA} Üye Ara")
    print(f"  {KALIN}[4]{SIFIRLA} Üye Güncelle")
    print(f"  {KALIN}[5]{SIFIRLA} Üye Sil")
    print(f"  {KALIN}[0]{SIFIRLA} Geri")
    print()


def odunc_menu():
    baslik_bas("🔄  ÖDÜNÇ / İADE")
    print(f"  {KALIN}[1]{SIFIRLA} Kitap Ödünç Ver")
    print(f"  {KALIN}[2]{SIFIRLA} Kitap İade Al")
    print(f"  {KALIN}[3]{SIFIRLA} Aktif Ödünçleri Listele")
    print(f"  {KALIN}[4]{SIFIRLA} Tüm Ödünç Geçmişi")
    print(f"  {KALIN}[0]{SIFIRLA} Geri")
    print()


def rapor_menu():
    baslik_bas("📊  RAPORLAR")
    print(f"  {KALIN}[1]{SIFIRLA} Gecikmiş Kitaplar")
    print(f"  {KALIN}[2]{SIFIRLA} Müsait Kitap Sayıları")
    print(f"  {KALIN}[0]{SIFIRLA} Geri")
    print()


# ─── Tablo Yazdırma ─────────────────────────────────────────
def kitap_tablosu(kitaplar):
    if not kitaplar:
        uyari("Gösterilecek kitap yok.")
        return
    print(f"\n{'ID':<5} {'Başlık':<30} {'Yazar':<22} {'Tür':<15} {'Yıl':<6} {'Adet':<6} {'Müsait'}")
    print("─" * 95)
    for k in kitaplar:
        musait_renk = YESIL if k["musait_adet"] > 0 else KIRMIZI
        tur = (k["tur"] or "-")
        print(
            f"{k['id']:<5} {k['baslik'][:28]:<30} {k['yazar'][:20]:<22} "
            f"{tur[:13]:<15} {(str(k['yil']) or '-'):<6} "
            f"{k['adet']:<6} {musait_renk}{k['musait_adet']}{SIFIRLA}"
        )
    print()


def uye_tablosu(uyeler):
    if not uyeler:
        uyari("Gösterilecek üye yok.")
        return
    print(f"\n{'ID':<5} {'Ad Soyad':<28} {'E-posta':<30} {'Telefon':<15} {'Tür'}")
    print("─" * 90)
    for u in uyeler:
        ad_soyad = f"{u['ad']} {u['soyad']}"
        print(
            f"{u['id']:<5} {ad_soyad[:26]:<28} {(u['email'] or '')[:28]:<30} "
            f"{(u['telefon'] or '-'):<15} {u['uyelik_turu']}"
        )
    print()


def odunc_tablosu(kayitlar):
    if not kayitlar:
        uyari("Gösterilecek ödünç kaydı yok.")
        return
    print(f"\n{'ID':<5} {'Kitap':<30} {'Üye':<24} {'Ödünç':<12} {'Beklenen İade':<14} {'Durum'}")
    print("─" * 100)
    bugun = date.today().isoformat()
    for r in kayitlar:
        durum = r["durum"]
        if durum == "iade_edildi":
            durum_str = f"{YESIL}iade edildi{SIFIRLA}"
        elif str(r["beklenen_iade"]) < bugun:
            durum_str = f"{KIRMIZI}gecikmiş{SIFIRLA}"
        else:
            durum_str = f"{CYAN}aktif{SIFIRLA}"

        print(
            f"{r['id']:<5} {r['baslik'][:28]:<30} {r['uye_adi'][:22]:<24} "
            f"{r['odunc_tarihi']:<12} {r['beklenen_iade']:<14} {durum_str}"
        )
    print()


def giris_al(istem: str, zorunlu: bool = True) -> str:
    """Kullanıcıdan girdi alır; zorunlu ise boş bırakılamaz."""
    while True:
        deger = input(f"  {istem}: ").strip()
        if deger or not zorunlu:
            return deger
        hata("Bu alan boş bırakılamaz.")


def sayi_giris(istem: str, zorunlu: bool = True):
    """Kullanıcıdan tamsayı alır."""
    while True:
        deger = input(f"  {istem}: ").strip()
        if not deger and not zorunlu:
            return None
        try:
            return int(deger)
        except ValueError:
            hata("Lütfen geçerli bir sayı girin.")
