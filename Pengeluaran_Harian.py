
from datetime import date

print("===================================")
print("   PENGELUARAN HARIAN MAHASISWA")
print("===================================")

# Input data mahasiswa
nama = input("Masukkan nama mahasiswa: ")
uang_saku = int(input("Masukkan uang saku hari ini: Rp "))

# Input pengeluaran
makan = int(input("Pengeluaran makan: Rp "))
transportasi = int(input("Pengeluaran transportasi: Rp "))
jajan = int(input("Pengeluaran jajan: Rp "))
lainnya = int(input("Pengeluaran lainnya: Rp "))

# Menghitung total pengeluaran
total = makan + transportasi + jajan + lainnya

# Menghitung sisa uang
sisa = uang_saku - total

# Menghitung persentase pengeluaran
persentase = (total / uang_saku) * 100

# Menampilkan hasil
print("\n========== HASIL ==========")
print("Tanggal:", date.today())
print("Nama:", nama)
print("Uang saku: Rp", uang_saku)

print("\nRincian Pengeluaran:")
print("Makan: Rp", makan)
print("Transportasi: Rp", transportasi)
print("Jajan: Rp", jajan)
print("Lainnya: Rp", lainnya)

print("\nTotal pengeluaran: Rp", total)
print("Sisa uang: Rp", sisa)

# Menentukan status pengeluaran
if total > uang_saku:
    print("Status: Pengeluaran melebihi uang saku!")
elif total == uang_saku:
    print("Status: Uang saku habis.")
else:
    print("Status: Pengeluaran masih aman.")

print("Persentase penggunaan uang:",
      round(persentase, 2), "%")

print("===========================")
