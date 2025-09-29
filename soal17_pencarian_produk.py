# Soal 17: Pencarian Produk
# Program mencari produk dalam daftar sederhana

# daftar produk
produk = ["Laptop", "Printer", "Mouse", "Keyboard"]

# input
cari = input("Masukkan nama produk yang ingin dicari: ")

# proses dan output
if cari in produk:
    print(cari, "ditemukan dalam daftar produk")
else:
    print(cari, "tidak ditemukan dalam daftar produk")