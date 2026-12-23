import os
import time
from getpass import getpass

CYAN = "\033[96m"
HIJAU = "\033[92m"
MERAH = "\033[91m"
KUNING = "\033[93m"
TEBAL = "\033[1m"
RESET = "\033[0m"

LEBAR = 44


def bersihkan_layar():
    # Sekaligus mengaktifkan warna ANSI di Windows
    os.system("cls" if os.name == "nt" else "clear")


def header():
    print(CYAN + "╔" + "═" * LEBAR + "╗")
    print("║" + " " * LEBAR + "║")
    print("║" + TEBAL + "MINI SIAKAD".center(LEBAR) + RESET + CYAN + "║")
    print("║" + "Sistem Informasi Akademik".center(LEBAR) + "║")
    print("║" + " " * LEBAR + "║")
    print("╚" + "═" * LEBAR + "╝" + RESET)
    
def menu_awal():
    os.system("")  # mengaktifkan warna di Windows
    print()
    header()
    print("  " + HIJAU + "[1]" + RESET + " Login")
    print("  " + MERAH + "[0]" + RESET + " Keluar")
    print("  " + "─" * (LEBAR - 2))

def form_login():
    """Menampilkan form login, lalu mengembalikan (username, password)."""
    bersihkan_layar()
    header()
    print(KUNING + "  Silakan login untuk melanjutkan" + RESET)
    print("  " + "─" * (LEBAR - 2))
    username = input("  Username : ").strip()
    # Password sengaja tidak terlihat saat diketik
    password = getpass("  Password : ").strip()
    print("  " + "─" * (LEBAR - 2))
    return username, password


def pesan_berhasil(nama):
    print(HIJAU + f"  ✔ Login berhasil. Selamat datang, {nama}!" + RESET)
    time.sleep(1.5)


def pesan_gagal():
    print(MERAH + "  ✘ Username atau password salah." + RESET)
    time.sleep(1.5)


if __name__ == "__main__":
    # Uji tampilan saja (akun contoh: admin / admin)
    while True:
        u, p = form_login()
        if u == "admin" and p == "admin":
            pesan_berhasil(u)
            break
        pesan_gagal()
