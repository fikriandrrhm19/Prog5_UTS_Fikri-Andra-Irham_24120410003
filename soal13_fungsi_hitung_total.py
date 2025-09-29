# Soal 13: Fungsi hitung_total
# Program membuat fungsi untuk menghitung total belanja

# proses: definisi fungsi
def hitung_total(harga, jumlah):
    total = harga * jumlah
    return total

# input
harga = int(input("Inputkan harga barang (Rp): "))
jumlah = int(input("Inputkan jumlah barang: "))

# output
print("Total harga = Rp.", hitung_total(harga, jumlah))