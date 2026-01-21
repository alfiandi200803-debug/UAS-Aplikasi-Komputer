#Aplikasi Bangun Datar
# Menghitung Luas dan Keliling

import math 
#  bangun datar
bangun_datar = ["Persegi", "Persegi Panjang", "Lingkaran", "Segitiga", "Travesium"]

#  menghitung persegi
def persegi(sisi):
    luas = sisi * sisi
    keliling = 4 * sisi
    return luas, keliling

# persegi panjang
def persegi_panjang(panjang, lebar):
    luas = panjang * lebar
    keliling = 2 * (panjang + lebar)
    return luas, keliling

#  lingkaran
def lingkaran(jari):
    luas = math.pi * jari * jari
    keliling = 2 * math.pi * jari
    return luas, keliling

#  segitiga
def segitiga(alas, tinggi, sisi1, sisi2, sisi3):
    luas = 0.5 * alas * tinggi
    keliling = sisi1 + sisi2 + sisi3
    return luas, keliling

# travesium
def Travesium(sisi_sejajar1, sisi_sejajar2, tinggi,miring1, miring2):
    luas = (sisi_sejajar1 + sisi_sejajar2) * 0.5 * tinggi
    keliling = sisi_sejajar1 + sisi_sejajar2 + miring1 + miring2 
    return luas, keliling

while True:
    print("\n=== PILIHAN BANGUN DATAR ===")
    for i in range(len(bangun_datar)):
        print(f"{i+1}. {bangun_datar[i]}")
    print("6. Keluar")

    pilihan = int(input("hallo selamat datang silahkan pilih 1 - 5 ya untuk bangun datarnya: "))

    if pilihan == 1:
        sisi = float(input("Masukkan sisi: "))
        l, k = persegi(sisi)
        print("Luas:", l)
        print("Keliling:", k)

    elif pilihan == 2:
        p = float(input("Masukkan panjang: "))
        l = float(input("Masukkan lebar: "))
        luas, kel = persegi_panjang(p, l)
        print("Luas:", luas)
        print("Keliling:", kel)

    elif pilihan == 3:
        r = float(input("Masukkan jari-jari: "))
        luas, kel = lingkaran(r)
        print("Luas:", luas)
        print("Keliling:", kel)

    elif pilihan == 4:
        alas = float(input("Masukkan alas: "))
        tinggi = float(input("Masukkan tinggi: "))
        s1 = float(input("Masukkan sisi 1: "))
        s2 = float(input("Masukkan sisi 2: "))
        s3 = float(input("Masukkan sisi 3: "))
        luas, kel = segitiga(alas, tinggi, s1, s2, s3)
        print("Luas:", luas)
        print("Keliling:", kel)

    elif pilihan == 5:
        sisi_sejajar1 = float (input("masukkan sisi sejajar 1: "))
        sisi_sejajar2 = float (input("masukkan sisi sejajar 2: "))
        tinggi = float (input("masukkan tingginya: "))
        miring1 =  float(input("masukkan nilai miring 1: "))
        miring2 = float (input("masukkan nilai miring 2: "))
        luas, keliling = Travesium (sisi_sejajar1, sisi_sejajar2, tinggi, miring1, miring2)
        print("luasnya adalah:", luas)
        print ("kelilingnya adalah:", keliling)
        

    elif pilihan == 6:
        print("Terima kasih telah menggunakan aplikasi ini teman")
        break

    else:
        print("Pilihan tidak valid!")
