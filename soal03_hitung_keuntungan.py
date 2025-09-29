# Soal 3: Hitung Keuntungan Toko
# Program menghitung keuntungan toko dalam sehari

# input
pemasukan = int(input("Inputkan total pemasukan: "))
pengeluaran = int(input("Inputkan total pengeluaran: "))

# proses
keuntungan = pemasukan - pengeluaran

# output nilai keuntungan
print("Keuntungan hari ini =", keuntungan)

# output status
if keuntungan > 0:
    print("Status: Untung")
elif keuntungan == 0:
    print("Status: Impas")
else:
    print("Status: Rugi")
