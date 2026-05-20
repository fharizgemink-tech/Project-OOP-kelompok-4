class Garansi:
    def __init__(self, jenis_kendaraan, lama_garansi, status_garansi):
        self.jenis_kendaraan = jenis_kendaraan
        self.lama_garansi = lama_garansi
        self.status_garansi = status_garansi

    def tampilkan_garansi(self):
        print(f"jenis kendaraan: {self.jenis_kendaraan}")
        print(f"Lama garansi: {self.lama_garansi} hari")
        print(f"Status garansi: {self.status_garansi}")
        