class Servis:
    
    def __init__(self, jenis_servis, cc=0, jumlah_pintu=0):
        self.jenis_servis = jenis_servis
        self.cc = cc
        self.jumlah_pintu = jumlah_pintu
        self.__riwayat_servis = []

    @property
    def riwayat_servis(self):
        return self.__riwayat_servis

    @riwayat_servis.setter
    def riwayat_servis(self,servis_baru):
        self.__riwayat_servis.append(servis_baru)
    
    
    def hitung_biaya(self):
        if self.jenis_servis == "ganti oli":
            return 75000
        elif self.jenis_servis == "servis ringan":
            return 150000
        elif self.jenis_servis == "tune up":
            return 300000
        else:
            return 0

    def hitung_biaya_jumlah_pintu(self):
        if self.jumlah_pintu <= 0:
            return 0
        if self.jumlah_pintu >= 2:
            return 150000
        return 200000

    def hitung_biaya_cc(self):
        if self.cc <= 100:
            return 0
        elif self.cc <= 150:
            return 15000
        elif self.cc <= 200:
            return 30000
        else:
            return 50000

    def hitung_total(self):
        harga = self.hitung_biaya()
        biaya_cc = self.hitung_biaya_cc()
        biaya_total_pintu = self.hitung_biaya_jumlah_pintu()
        pajak = 0.1 * (harga + biaya_cc + biaya_total_pintu)
        total = harga + biaya_cc + biaya_total_pintu + pajak
        return total

    def tampilkan_biaya(self):
     print(f"Jenis Servis: {self.jenis_servis}")
     print(f"Biaya Tambahan CC: Rp {self.hitung_biaya_cc()}")
     print(f"Biaya Tambahan pintu mobil: Rp {self.hitung_biaya_jumlah_pintu()} ")
     print(f"Biaya Servis: Rp {self.hitung_biaya()}")
     print(f"Pajak: Rp {0.1 * (self.hitung_biaya() + self.hitung_biaya_cc() + self.hitung_biaya_jumlah_pintu())}")
     print(f"Total Bayar: Rp {self.hitung_total()}")