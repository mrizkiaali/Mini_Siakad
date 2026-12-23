from services import Kelola_Dosen
from services.Kelola_Dosen import KelolaDosen
from services.kelola_mahasiswa import KelolaMahasiswa
from models.pengguna import Admin, Dosen, Mahasiswa
from services.penyimpanan import PenyimpananJSON
from tampilan_login import form_login, pesan_berhasil, pesan_gagal, menu_awal

class SIAKAD:
    KELAS_PERAN = {"admin": Admin, "dosen": Dosen, "mahasiswa": Mahasiswa}

    def __init__(self):
        self.db = PenyimpananJSON()
        if not self.db.baca("pengguna.json"):
            self.db.simpan("pengguna.json", [{
                "username": "admin", "password": "admin123",
                "role": "admin", "nama": "Admin BAAK"}])

    def login(self, username, password):
        for data in self.db.baca("pengguna.json"):
            kelas = self.KELAS_PERAN[data["role"]]
            user = kelas(data["username"], data["password"], data["nama"])
            if user.login(username, password):
                return user
        return None

    def jalankan(self):
        while True:
                menu_awal()
                pilihan = input("Pilih: ").strip()
                if pilihan == "0":
                    break
                if pilihan != "1":
                    print("Pilihan tidak valid.")
                    continue
                username, password = form_login()
                user = self.login(username, password)
                if user is None:
                    pesan_gagal()
                    continue
                pesan_berhasil(username)
                self.jalankan_sesi(user)

    def jalankan_sesi(self, user):
            while True:
              user.tampilkan_menu()
              pilihan = input("Pilih: ").strip()
              if pilihan == "0":
                 user.logout()
                 return
              elif pilihan == "1" and isinstance(user, Admin):
                KelolaMahasiswa(self.db).menu()
              elif pilihan == "2" and isinstance(user, Admin):
                KelolaDosen(self.db).menu()
              else:
                print("Pilihan tidak valid.")