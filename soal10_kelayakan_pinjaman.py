# Soal 10: Kelayakan Pinjaman Bank
# Program menentukan nasabah layak pinjaman atau tidak

# input
gaji = int(input("Inputkan gaji bulanan (Rp): "))
hutang = input("Apakah ada hutang? (ada/tidak): ")

# proses dan output
if gaji > 3000000 and hutang == "tidak":
    print("\nStatus: Layak mendapat pinjaman")
else:
    print("\nStatus: Tidak layak mendapat pinjaman")