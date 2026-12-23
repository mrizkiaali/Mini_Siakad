from abc import ABC, abstractmethod

class Pengguna(ABC):
    def __init__(self, username, password, nama):
        self.username = username
        self._password = password
        self.nama = nama

    def login(self, username, password):
        return self.username == username and self._password == password

    def logout(self):
        print(f"{self.nama} telah logout.")

    @abstractmethod
    def tampilkan_menu(self):
        pass
class Admin(Pengguna):
    def tampilkan_menu(self):
        print("\n=== MENU ADMIN ===")
        print("1 Kelola Data Mahasiswa")
        print("2. Kelola Data Dosen")
        print("0. Logout")

class Dosen(Pengguna):
    def tampilkan_menu(self):
        print("\n=== MENU DOSEN ===")
        print("0. Logout")

class Mahasiswa(Pengguna):
    def tampilkan_menu(self):
        print("\n=== MENU MAHASISWA ===")
        print("0. Logout")