nama = input("Masukkan nama: ")
nim = input("Masukkan NIM: ")
dua_digit = nim[-2:]
angka = int(dua_digit)

# TODO 1: if-else untuk genap / ganjil
if angka % 2 == 0:
    jenis = "Genap"
else:
    jenis = "Ganjil"

# TODO 2: if-else untuk angka >= 50
if angka >= 50:
    kategori = "50 atau lebih"
else:
    kategori = "Kurang dari 50"

print("========== ANALISIS NIM ==========")
print("Nama           :", nama.title())
print("NIM            :", nim)
print("Dua digit akhir:", dua_digit)
print("Jenis bilangan :", jenis)
print("Kategori angka :", kategori)
print("=================================")
