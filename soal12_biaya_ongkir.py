# Soal 12: Biaya Ongkir
# Program menghitung ongkos kirim berdasarkan berat barang

# input
berat = float(input("Inputkan berat barang (kg): "))

# proses
if berat <= 5:
    ongkir = 20000
else:
    ongkir = 20000 + (berat - 5) * 3000

# output
print("Total ongkir = Rp.", ongkir)