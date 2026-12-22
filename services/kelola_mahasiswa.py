class KelolaMahasiswa:
    def __init__(self, db):
        self.db = db

    def menu(self):
        aksi = {"1": self.tambah, "2": self.tampilkan,
                "3": self.ubah, "4": self.hapus}
        while True:
            print("\n=== KELOLA DATA MAHASISWA ===")
            print("1. Tambah\n2. Tampilkan\n3. Ubah\n4. Hapus\n0. Kembali")
            pilihan = input("Pilih: ").strip()
            if pilihan == "0":
                return
            if pilihan in aksi:
                aksi[pilihan]()
            else:
                print("Pilihan tidak valid.")

    def cari(self, semua, nim):
        for data in semua:
            if data["role"] == "mahasiswa" and data["username"] == nim:
                return data
        return None

    def input_angkatan(self, lama=""):
        while True:
            nilai = input("Angkatan (contoh 2025): ").strip() or lama
            if len(nilai) == 4 and nilai.isdecimal():
                return nilai
            print("Angkatan harus antara  2000 dan 2027.")

    def input_wajib(self, label, lama=""):
        while True:
            nilai = input(f"{label}: ").strip() or lama
            if nilai:
                return nilai
            print(f"{label} tidak boleh kosong.")

    def tambah(self):
        semua = self.db.baca("pengguna.json")
        nim = input("NIM: ").strip()
        if not nim.isdecimal():
            print("NIM harus berupa angka.")
            return
        if any(d["username"] == nim for d in semua):
            print("NIM sudah terdaftar.")
            return
        semua.append({
            "username": nim, "password": nim, "role": "mahasiswa",
            "nama": self.input_wajib("Nama"),
            "prodi": self.input_wajib("Prodi"),
            "angkatan": self.input_angkatan()})
        self.db.simpan("pengguna.json", semua)
        print("Mahasiswa ditambahkan. Password awal = NIM.")

    def tampilkan(self):
        daftar = [d for d in self.db.baca("pengguna.json")
                  if d["role"] == "mahasiswa"]
        if not daftar:
            print("Belum ada data mahasiswa.")
        for d in daftar:
            print(f"{d['username']} | {d['nama']} | {d['prodi']} | {d['angkatan']}")

    def ubah(self):
        semua = self.db.baca("pengguna.json")
        data = self.cari(semua, input("NIM yang diubah: ").strip())
        if data is None:
            print("Mahasiswa tidak ditemukan.")
            return
        print("Tekan Enter jika tidak ingin mengubah.")
        data["nama"] = self.input_wajib("Nama", data["nama"])
        data["prodi"] = self.input_wajib("Prodi", data["prodi"])
        data["angkatan"] = self.input_angkatan(data["angkatan"])
        self.db.simpan("pengguna.json", semua)
        print("Data diubah.")

    def hapus(self):
        semua = self.db.baca("pengguna.json")
        data = self.cari(semua, input("NIM yang dihapus: ").strip())
        if data is None:
            print("Mahasiswa tidak ditemukan.")
            return
        for file in ("krs.json", "nilai.json"):
            if any(x["nim"] == data["username"] for x in self.db.baca(file)):
                print("Tidak bisa dihapus, masih punya KRS atau nilai.")
                return
        if input(f"Hapus {data['nama']}? (y/n): ").strip().lower() == "y":
            semua.remove(data)
            self.db.simpan("pengguna.json", semua)
            print("Data dihapus.")