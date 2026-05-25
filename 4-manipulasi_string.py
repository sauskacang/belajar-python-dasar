nama = "python ular"
print("Halo, " + nama + "! Selamat datang di dunia pemrograman Python.")


print(nama[0]) # print karakter pertama
print(nama[1]) # rint karakter kedua
print(nama[2]) # print karakter ketiga
print(nama[3]) # print karakter keempat
print(nama[4]) # print karakter kelima
print(nama[5]) # print karakter keenam

print(nama[0:3]) # print karakter pertama sampai ketiga
#kalau tidak disebutkan di awal maka default 0
print(nama[:3]) # print karakter pertama sampai ketiga
#kalau tidak disebutkan di akhir maka default sampai akhir
print(nama[3:]) # print karakter keempat sampai akhir
print(nama[:]) # print semua karakter


#function upper untuk mengubah semua karakter menjadi huruf besar
print(nama.upper())
#function lower untuk mengubah semua karakter menjadi huruf kecil
print(nama.lower())
#function capitalize untuk mengubah karakter pertama menjadi huruf besar dan sisanya menjadi huruf kecil
print(nama.capitalize())
#function title untuk mengubah karakter pertama dari setiap kata menjadi huruf besar dan sisanya menjadi huruf kecil
print(nama.title())

#functiion strip untuk menghapus spasi di awal dan akhir string
nama2 = "   python ular   "
print(nama2.strip())
# function replace untuk mengganti kata python dengan java

print(nama.replace("python", "java"))

print(nama.count("a")) # menghitung jumlah karakter a dalam string

print(nama.find("u")) # mencari posisi karakter u dalam string, jika tidak ditemukan maka akan mengembalikan -1 

kalimat = "baris pertama \n baris kedua"
# string interpolation dengan f-string untuk menyisipkan variabel ke dalam string
nama = f"Nama:\t{nama.upper()}"
print(kalimat) # \n untuk membuat baris baru
print(nama) # \t untuk membuat tab

harga = 10000
jumlah = 5
print(f"Harga total: {harga * jumlah}") # menghitung harga total dengan f-string