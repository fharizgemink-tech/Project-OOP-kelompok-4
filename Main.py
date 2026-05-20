from data_kendaraan import Motor, Mobil
from biaya import Servis
from garansi import Garansi

print("===== FASTFIX GARAGE =====")

kendaraan = input("Masukkan jenis kendaraan (motor/mobil): ").lower()

plat = input("Masukkan plat nomor: ")
merk = input("Masukkan merk kendaraan: ")
tahun = input("Masukkan tahun kendaraan: ")

if kendaraan == "motor":
    jenis_motor = input(
        "Masukkan jenis motor: ")
    cc = int(input("Masukkan CC motor: "))
    data = Motor(jenis_motor,plat,merk,tahun,cc)
elif kendaraan == "mobil":
    jenis_mobil = input("Masukkan jenis mobil: ")
    kursi = int(input("Masukkan jumlah kursi: "))
    cc = int(input("Masukkan CC mobil: "))
    data = Mobil(jenis_mobil,plat,merk,tahun,kursi,cc)
else:
    print("Jenis kendaraan tidak valid")
    exit()

jenis_servis = input("\nPilih jenis servis ""(ganti oli/servis ringan/tune up): ").lower()

servis = Servis(jenis_servis, data.cc, getattr(data, "jumlah_pintu", 0))
jumlah = int(input("\nBerapa riwayat servis?: "))

for i in range(jumlah):
    riwayat = input(f"Riwayat servis ke-{i+1}: ")
    servis.riwayat_servis = riwayat
    garansi = Garansi(kendaraan,7,"Aktif")


print("\n===== DATA KENDARAAN =====")
print(f"Plat Nomor: {data.plat}")
print(f"Merk Kendaraan: {data.merk}")
print(f"Tahun Kendaraan: {data.tahun}")


if kendaraan == "motor":
    print(f"Jenis Motor: {data.jenis}")
    print(f"CC Motor: {data.cc}")
elif kendaraan == "mobil":
    print(f"Jenis Mobil: {data.jenis}")
    print(f"Jumlah Kursi: {data.jumlah_pintu}")
    print(f"CC Mobil: {data.cc}")
    

print("\n===== DATA BIAYA =====")

servis.tampilkan_biaya()
print(f"Riwayat Servis: " f"{servis.riwayat_servis} ")
print("\n===== DATA GARANSI =====")
garansi.tampilkan_garansi()