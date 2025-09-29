# Soal 11: Sistem Parkir
# Program menghitung biaya parkir berdasarkan jenis kendaraan

# input
kendaraan = input("Inputkan jenis kendaraan (Mobil/Motor): ")

# proses dan output
if kendaraan == "Mobil":
    print("Biaya parkir = Rp. 10.000")
elif kendaraan == "Motor":
    print("Biaya parkir = Rp. 5.000")
else:
    print("Jenis kendaraan tidak dikenali")