# #Kakluator Rumus Lingkaran
# import math
# import random

# r = random.randint(1, 10)
# luas = math.pi * (r ** 2)

# if luas > 50 :
#     print(f"{r} adalah jari-jari lingkaran")
#     print("Luas lingkaran lebih dari 50")
# else:
#     print(f"{r} adalah jari-jari lingkaran")
#     print("Luas lingkaran kurang dari 50")

# #//==//==//==//==//==//==//==//==//==//==//==//==#//==//==//==//==//==//==//==//==//==//==//==//==

# #Input Nilai Mahasiswa
# nilai_mentah = [88,72,95,60,88]
# nilai_unik = set(nilai_mentah)

# hasil = {"Lulus": [], "Remedial" : []}

# for skor in nilai_unik:
#     if skor >= 75:
#         hasil["Lulus"].append(skor)
#     else:
#         hasil["Remedial"].append(skor)

# print (hasil)

#//==//==//==//==//==//==//==//==//==//==//==//==#//==//==//==//==//==//==//==//==//==//==//==//==

#generator Kupon
import random
import string

huruf = string.ascii_uppercase
kupon_unik = set()

while len(kupon_unik) < 3:
    kode = "".join(random.choices(huruf, k=4))
    kupon_unik.add(kode)

kupon_final = tuple(kupon_unik)
print(kupon_final)