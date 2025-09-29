# Soal 18: Urutkan Harga Produk
# Program mengurutkan daftar harga produk dari termurah ke termahal
# Terdapat dua cara, yaitu menggunakan list.sort() dan manual bubble sort

# daftar harga produk
harga = [20000, 5000, 15000, 10000]

# Cara Pakai list.sort()
harga_bawaan = harga.copy()  # agar list asli tetap utuh
harga_bawaan.sort()
print("Daftar harga terurut (bawaan Python):", harga_bawaan)

# Cara Manual Bubble Sort
harga_manual = harga.copy()
n = len(harga_manual)

for i in range(n):
    for j in range(0, n-i-1):
        if harga_manual[j] > harga_manual[j+1]:
            harga_manual[j], harga_manual[j+1] = harga_manual[j+1], harga_manual[j]

print("Daftar harga terurut (manual):", harga_manual)