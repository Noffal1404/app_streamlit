nama= "Noffal Anggi Nugroho"
nim = 110125053
kelas = "SI01"
no_telp = 87835310301
alamat = "Komplek Pemadam Joglo, Kembangan, Jakarta Barat"

print("============PROFILE PRIBADI============")
print("Nama Saya Adalah    : ", nama)
print("NIM                 :",nim)
print("Kelas               : ", kelas)
print("No telepon          : ", no_telp)
print("Alamat              : ", alamat)

print("============IDENTITAS TEMAN SAYA============")

nama= "Adi"
nim = 110120119
kelas = "SI01"
no_telp = 82623765871
alamat = "Jalan intan 1"

print("Nama Saya Adalah    : ", nama)
print("NIM                 :",nim)
print("Kelas               : ", kelas)
print("No telepon          : ", no_telp)
print("Alamat              : ", alamat)

print("============MENCARI NILAI BERAT BADAN IDEAL============")

tb = int(input('Masukkan tinggi badan anda?'))
bb_ideal = (tb - 100)-(tb - 100) * 0.10

print("Berat Badan ideal kamu adalah", bb_ideal, "kg")


print("============KONVERSI DARI CELCIUS KE FARENHEIT============")

c = int(input('Berapa celcius?'))
f = (c * 9/5) + 32

print(c, "celcius sama dengan  :", f, "farenheit")


print("============MENCARI LUAS DAN KELILING ALAS TABUNG============")
r = int(input('Masukkan jari-jari?'))
t = int(input('Masukkan tinggi nya?'))

luas = 2 * 3.14 * r * (r + t)
keliling = 2 * 3.14 * r * t

print ('Luas Tabung adalah :', luas)
print ('Keliling Alas Tabung adalah :', keliling)

print ("SELESAIII!!!!!!!!!")