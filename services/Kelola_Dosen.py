from services.kelola_mahasiswa import KelolaMahasiswa

class KelolaDosen(KelolaMahasiswa):
    def menu(self):
        aksi = {"1": self.tambah, "2": self.tampilkan,
                "3": self.ubah, "4": self.hapus}
        while True:
            print("\n=== KELOLA DATA DOSEN ===")
            print("1. Tambah\n2. Tampilkan\n3. Ubah\n4. Hapus\n0. Kembali")
            pilihan = input("Pilih: ").strip()
            if pilihan == "0":
                return
            if pilihan in aksi:
                aksi[pilihan]()
            else:
                print("Pilihan tidak valid.")

    def cari(self, semua, nidn):
        for data in semua:
            if data["role"] == "dosen" and data["username"] == nidn:
                return data
        return None

    def tambah(self):
        semua = self.db.baca("pengguna.json")
        nidn = input("NIDN: ").strip()
        if not nidn.isdecimal():
            print("NIDN harus berupa angka.")
            return
        if any(d["username"] == nidn for d in semua):
            print("NIDN/username sudah terdaftar.")
            return
        semua.append({
            "username": nidn,
            "password": input("Password (Enter = NIDN): ") or nidn,
            "role": "dosen",
            "nama": self.input_wajib("Nama"),
            "prodi": self.input_wajib("Prodi")})
        self.db.simpan("pengguna.json", semua)
        print("Dosen ditambahkan.")

    def tampilkan(self):
        daftar = [d for d in self.db.baca("pengguna.json")
                  if d["role"] == "dosen"]
        if not daftar:
            print("Belum ada data dosen.")
        for d in daftar:
            print(f"{d['username']} | {d['nama']} | {d['prodi']}")

    def ubah(self):
        semua = self.db.baca("pengguna.json")
        data = self.cari(semua, input("NIDN yang diubah: ").strip())
        if data is None:
            print("Dosen tidak ditemukan.")
            return
        print("Tekan Enter jika tidak ingin mengubah.")
        data["nama"] = self.input_wajib("Nama", data["nama"])
        data["prodi"] = self.input_wajib("Prodi", data["prodi"])
        data["password"] = input("Password baru: ") or data["password"]
        self.db.simpan("pengguna.json", semua)
        print("Data diubah.")

    def hapus(self):
        semua = self.db.baca("pengguna.json")
        data = self.cari(semua, input("NIDN yang dihapus: ").strip())
        if data is None:
            print("Dosen tidak ditemukan.")
            return
        if any(k["nidn"] == data["username"] for k in self.db.baca("kelas.json")):
            print("Tidak bisa dihapus, dosen masih mengampu kelas.")
            return
        if input(f"Hapus {data['nama']}? (y/n): ").strip().lower() == "y":
            semua.remove(data)
            self.db.simpan("pengguna.json", semua)
            print("Data dihapus.")