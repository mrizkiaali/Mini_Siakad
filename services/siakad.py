from services.kelola_mahasiswa import KelolaMahasiswa
from models.pengguna import Admin, Dosen, Mahasiswa
from services.penyimpanan import PenyimpananJSON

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
            print("\n=== MINI SIAKAD ===")
            print("1. Login")
            print("0. Keluar")
            pilihan = input("Pilih: ").strip()
            if pilihan == "0":
                break
            if pilihan != "1":
                print("Pilihan tidak valid.")
                continue
            user = self.login(input("Username: ").strip(), input("Password: "))
            if user is None:
                print("Username atau password salah.")
                continue
            self.jalankan_sesi(user)

    def jalankan_sesi(self, user):
        while True:
            user.tampilkan_menu()
            pilihan = input("Pilih: ").strip()
            if pilihan == "0":
                user.logout()
                break
            if isinstance(user, Admin)and pilihan == "1":
                KelolaMahasiswa(self.db).menu()
            else:
                print("Pilihan tidak valid.")