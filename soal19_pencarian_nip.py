# Soal 19: Pencarian NIP Karyawan
# Program mencari NIP karyawan tertentu
# Terdapat dua cara, yaitu versi Python bawaan dan versi manual

# daftar NIP karyawan
nip_list = [101, 102, 103, 104, 105]

# input
cari_nip = int(input("Masukkan NIP yang ingin dicari: "))

# Cara 1 Versi Python bawaan
if cari_nip in nip_list:
    print("Output dari Code dengan Modul Python: NIP", cari_nip, "ditemukan")
else:
    print("Output dari Code dengan Modul Python: NIP", cari_nip, "tidak ditemukan")

# Cara 2 Versi manual
ditemukan = False
for nip in nip_list:
    if nip == cari_nip:
        ditemukan = True
        break

if ditemukan:
    print("Output dari Code Manual: NIP", cari_nip, "ditemukan")
else:
    print("Output dari Code Manual: NIP", cari_nip, "tidak ditemukan")