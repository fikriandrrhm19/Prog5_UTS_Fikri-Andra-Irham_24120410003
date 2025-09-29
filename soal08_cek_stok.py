# Soal 8: Cek Stok Barang
# Program mengecek apakah stok barang hampir habis

# input
stok = int(input("Inputkan jumlah stok barang: "))

# proses dan output
if stok < 10:
    print("Status: Stok hampir habis")
else:
    print("Status: Stok aman")