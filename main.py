"""
main.py
-------
Kütüphane Yönetim Sistemi — Giriş Noktası

Çalıştırma:
    python main.py
"""

import sys
import os

# Proje kökünü Python yoluna ekle (modüllerin birbirini bulması için)
sys.path.insert(0, os.path.dirname(__file__))

from database.db   import initialize_db
from cli           import gorunum  as G
from cli           import komutlar as K


def kitap_dongusu():
    """Kitap alt menüsü döngüsü."""
    while True:
        G.kitap_menu()
        secim = input("  Seçiminiz: ").strip()
        if   secim == "1": K.kitap_ekle()
        elif secim == "2": K.kitap_listele()
        elif secim == "3": K.kitap_ara()
        elif secim == "4": K.kitap_guncelle()
        elif secim == "5": K.kitap_sil()
        elif secim == "0": break
        else: G.hata("Geçersiz seçim.")
        input("\n  [Enter] ile devam edin...")


def uye_dongusu():
    """Üye alt menüsü döngüsü."""
    while True:
        G.uye_menu()
        secim = input("  Seçiminiz: ").strip()
        if   secim == "1": K.uye_ekle()
        elif secim == "2": K.uye_listele()
        elif secim == "3": K.uye_ara()
        elif secim == "4": K.uye_guncelle()
        elif secim == "5": K.uye_sil()
        elif secim == "0": break
        else: G.hata("Geçersiz seçim.")
        input("\n  [Enter] ile devam edin...")


def odunc_dongusu():
    """Ödünç/iade alt menüsü döngüsü."""
    while True:
        G.odunc_menu()
        secim = input("  Seçiminiz: ").strip()
        if   secim == "1": K.odunc_ver()
        elif secim == "2": K.iade_al()
        elif secim == "3": K.aktif_oduncler_listele()
        elif secim == "4": K.odunc_gecmisi()
        elif secim == "0": break
        else: G.hata("Geçersiz seçim.")
        input("\n  [Enter] ile devam edin...")


def rapor_dongusu():
    """Rapor alt menüsü döngüsü."""
    while True:
        G.rapor_menu()
        secim = input("  Seçiminiz: ").strip()
        if   secim == "1": K.gecikmiş_raporu()
        elif secim == "2": K.musait_raporu()
        elif secim == "0": break
        else: G.hata("Geçersiz seçim.")
        input("\n  [Enter] ile devam edin...")


def main():
    """Ana uygulama döngüsü."""
    initialize_db()   # Veritabanını ve tabloları hazırla

    while True:
        G.ana_menu()
        secim = input("  Seçiminiz: ").strip()
        if   secim == "1": kitap_dongusu()
        elif secim == "2": uye_dongusu()
        elif secim == "3": odunc_dongusu()
        elif secim == "4": rapor_dongusu()
        elif secim == "0":
            print("\n  👋  Güle güle!\n")
            break
        else:
            G.hata("Geçersiz seçim, tekrar deneyin.")


if __name__ == "__main__":
    main()
