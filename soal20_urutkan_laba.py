# Soal 20: Urutkan Laba Bulanan
# Program mengurutkan data laba bulanan dari terkecil ke terbesar
# Terdapat dua cara, yaitu menggunakan list.sort() dan manual bubble sort

# daftar laba bulanan
laba = [5_000_000, 8_000_000, 3_000_000, 10_000_000]

# Cara 1 Pakai list.sort()
laba_bawaan = laba.copy()
laba_bawaan.sort()
print("Daftar laba terurut (dari modul bawaan Python):", laba_bawaan)

# Cara 2 Manual Bubble Sort
laba_manual = laba.copy()
n = len(laba_manual)

for i in range(n):
    for j in range(0, n-i-1):
        if laba_manual[j] > laba_manual[j+1]:
            laba_manual[j], laba_manual[j+1] = laba_manual[j+1], laba_manual[j]

print("Daftar laba terurut (dari code manual):", laba_manual)