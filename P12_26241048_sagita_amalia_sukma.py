# Tugas Pertemuan 12 - Operator Logika
# Nama: Sagita amalia sukma
# NIM: 26241048
# Prodi: Pendidikan Teknologi Informasi

a = int(input("Digit A: "))
b = int(input("Digit B: "))

kondisi1 = a >= 5
kondisi2 = b >= 5

print("Kondisi 1:", kondisi1)
print("Kondisi 2:", kondisi2)

print("NOT:", not kondisi1)
print("AND:", kondisi1 and kondisi2)
print("OR :", kondisi1 or kondisi2)
print("XOR:", kondisi1 ^ kondisi2)

# OR bernilai True jika minimal satu kondisi True,
# sedangkan XOR hanya True jika tepat satu kondisi True.


# Nama : Sagita Amalia Sukma
# NIM  : 26241048

nama = input("Masukkan nama lengkap: ")
nim = input("Masukkan NIM: ")
nilai = float(input("Masukkan nilai akhir: "))
kehadiran = float(input("Masukkan kehadiran (%): "))

if nilai >= 85:
    huruf = "A"
elif nilai >= 70:
    huruf = "B"
elif nilai >= 55:
    huruf = "C"
else:
    huruf = "D"

if nilai >= 70 and kehadiran >= 80:
    status = "Lulus"
else:
    status = "Tidak Lulus"

print("========== HASIL AKADEMIK ==========")
print("Nama        :", nama.title())
print("NIM         :", nim)
print("Nilai Akhir :", nilai)
print("Kehadiran   :", kehadiran, "%")
print("Nilai Huruf :", huruf)
print("Status      :", status)
print("====================================")
