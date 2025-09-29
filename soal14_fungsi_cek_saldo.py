# Soal 14: Fungsi cek_saldo
# Program membuat fungsi untuk mengecek apakah saldo cukup atau minim

# proses: definisi fungsi
def cek_saldo(saldo):
    if saldo > 500000:
        return "Saldo cukup"
    else:
        return "Saldo minim"

# input
saldo = int(input("Inputkan jumlah saldo (Rp): "))

# output
print(cek_saldo(saldo))