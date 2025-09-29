# Soal 16: Modul Konversi Mata Uang
# Program membuat fungsi untuk mengkonversi USD ke Rupiah

# proses: definisi fungsi
def konversi_usd_ke_rupiah(usd):
    return usd * 15000

# input
usd = float(input("Masukkan jumlah USD: "))

# output
print("Nilai dalam Rupiah = Rp.", konversi_usd_ke_rupiah(usd))