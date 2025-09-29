# Soal 15: Fungsi bonus_penjualan
# Program membuat fungsi untuk menghitung bonus karyawan dari penjualan

# proses: definisi fungsi
def bonus_penjualan(total_penjualan):
    if total_penjualan > 10000000:
        return total_penjualan * 0.05
    else:
        return 0

# input
total_penjualan = int(input("Inputkan total penjualan (Rp): "))

# output
print("Nilai bonus = Rp.", bonus_penjualan(total_penjualan))