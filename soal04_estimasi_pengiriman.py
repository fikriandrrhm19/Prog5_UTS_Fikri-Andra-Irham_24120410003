# Soal 4: Estimasi Waktu Pengiriman
# Program menghitung estimasi lama perjalanan pengiriman barang

# input
jarak = float(input("Inputkan jarak pengiriman (km): "))
kecepatan = float(input("Inputkan kecepatan rata-rata (km/jam): "))

# proses
waktu = jarak / kecepatan

# output
print("Estimasi waktu perjalanan =", waktu, "jam")