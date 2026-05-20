from abc import ABC, abstractmethod
class Kendaraan(ABC):
    def __init__(self, jenis, plat, merk, tahun):
        self.jenis = jenis
        self.plat = plat
        self.merk = merk
        self.tahun = tahun

    @abstractmethod
    def jenis_servis(self):
        pass

class Motor(Kendaraan):
    def __init__(self, jenis, plat, merk, tahun,cc):
        super().__init__(jenis, plat, merk, tahun)
        self.cc = cc

    def jenis_servis(self):
        return"Servis Motor"
    

class Mobil(Kendaraan):
    def __init__(self, jenis, plat, merk, tahun, jumlah_pintu, cc):
        super().__init__(jenis, plat, merk, tahun)
        self.jumlah_pintu = jumlah_pintu
        self.cc = cc

    def jenis_servis(self):
        return"Servis Mobil"