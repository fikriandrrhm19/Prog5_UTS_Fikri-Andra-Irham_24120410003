# Soal 7: Saldo Tabungan
# Program menghitung saldo akhir tabungan

# input
saldo_awal = int(input("Inputkan saldo awal: "))
pemasukan = int(input("Inputkan jumlah pemasukan: "))
pengeluaran = int(input("Inputkan jumlah pengeluaran: "))

# proses
saldo_akhir = saldo_awal + pemasukan - pengeluaran

# output
print("\nSaldo akhir tabungan = Rp.", saldo_akhir)