# Soal 9: Diskon Belanja
# Program menghitung total harga setelah diskon

# input
total_belanja = int(input("Inputkan total belanja (Rp): "))

# proses
if total_belanja > 100000:
    diskon = total_belanja * 0.1
    harga_akhir = total_belanja - diskon
else:
    harga_akhir = total_belanja

# output
print("Total harga setelah diskon = Rp.", harga_akhir)