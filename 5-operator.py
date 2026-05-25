a = 10
b = 3 

print(a+b)
print(a-b)
print(a/b)

print(a%b)
print(a**b)

# operator penugasan
a += 5 # sama dengan a = a + 5
print(a)
a -= 5 # sama dengan a = a - 5
print(a)
a *= 5 # sama dengan a = a * 5
print(a)
a /= 5 # sama dengan a = a / 5
print(a)
 
print(a > b) # operator perbandingan
print(a < b)
print(a == b)
print(a != b)
print(a >= b)
print(a <= b)

nama1 = "Alice"
nama2 = "Bob"
nama3 = "Alice"

print(nama1 == nama2) # operator perbandingan string
print(nama1 == nama3)
print(nama1 != nama2)

umur = 25
print(umur > 18 and umur < 30)

hari = "Sabtu"
print(hari =="Sabtu" or hari == "Minggu")

aktif = True
print(not aktif)

nama_depan = "Majid"
nama_belakang = "Adam"
nama_lengkap = f"{nama_depan} {nama_belakang}" # operator f-string untuk string interpolation
print(nama_lengkap)

kata = "Python "
print(kata * 3) # operator perkalian untuk string, akan mengulang string sebanyak

garis = "-"

print(garis * 20) # operator perkalian untuk string, akan mengulang string sebanyak 20 kali
print("Majid" in nama_depan) # operator keanggotaan untuk string, akan mengembalikan True jika "Majid" ada dalam nama_depan

# prioritas
# 1. operator pangkat (**)
# 2. operator perkalian (*), pembagian (/), modulus (%)
# 3. operator penjumlahan (+), pengurangan (-)
# 4. operator perbandingan (>, <, ==, !=, >=, <=)
# 5. operator logika (and, or, not)
# 6. operator penugasan (+=, -=, *=, /=)