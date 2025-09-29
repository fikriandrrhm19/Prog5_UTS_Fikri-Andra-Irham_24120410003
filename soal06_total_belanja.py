# Soal 6: Total Belanja Pelanggan
# Program menghitung total harga belanja

# input
jumlah1 = int(input("Inputkan jumlah barang pertama: "))
harga1 = int(input("Inputkan harga barang pertama: "))

jumlah2 = int(input("Inputkan jumlah barang kedua: "))
harga2 = int(input("Inputkan harga barang kedua: "))

# proses
total = (jumlah1 * harga1) + (jumlah2 * harga2)

# output
print("\n===== HASIL PERHITUNGAN =====")
print("Total harga belanja Anda = Rp.", total)
