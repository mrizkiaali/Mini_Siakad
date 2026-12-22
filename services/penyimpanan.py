import json
import os

class PenyimpananJSON:
    def __init__(self, folder="data"):
        self.folder = folder
        os.makedirs(folder, exist_ok=True)

    def baca(self, nama_file):
        path = os.path.join(self.folder, nama_file)
        try:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        except FileNotFoundError:
            return []

    def simpan(self, nama_file, data):
        path = os.path.join(self.folder, nama_file)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)