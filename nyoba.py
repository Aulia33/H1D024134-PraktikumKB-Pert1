import random
import numpy as np

makanan = ["Nasi Goreng", "Mie Ayam", "Bakso", "Ayam Goreng", "Sate"]
kalori = [400, 350, 300, 450, 500]

total_kalori = 0
data_kalori = []

print("Program Menghitung Kalori Makanan")

while True:
    print("\nDaftar Menu:")

    for i in range(len(makanan)):
        print(i+1, ".", makanan[i], "-", kalori[i], "kalori")
    pilih = int(input("Pilih menu (1-5): "))

    if pilih >= 1 and pilih <= 5:
        print("Anda memilih:", makanan[pilih-1])
        print("Kalori:", kalori[pilih-1])
        
        total_kalori = total_kalori + kalori[pilih-1]
        data_kalori.append(kalori[pilih-1])

    else:
        print("Menu tidak ada")
    tanya = input("Tambah makanan lagi? (y/n): ")

    if tanya == "n":
        break

print("\nTotal kalori yang dikonsumsi:", total_kalori)

if len(data_kalori) > 0:
    rata = np.mean(data_kalori)
    print("Rata-rata kalori:", rata)
if total_kalori > 900:
    print("Kategori kalori: Tinggi")
elif total_kalori > 600:
    print("Kategori kalori: Sedang")
else:
    print("Kategori kalori: Rendah")

