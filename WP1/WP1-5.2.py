import math

class PersegiPanjang:
    def __init__(self, panjang, lebar):
        self.panjang = panjang
        self.lebar = lebar

    def hitung_luas(self):
        return self.panjang * self.lebar

    def luas(self):
        return print(f"Luas Persegi dari hasil {self.panjang} * {self.lebar} = {self.hitung_luas():.2f}")
    
class Lingkaran:
    def __init__(self, radius):
        self.radius = radius

    def hitung_luas(self):
        return math.pi * (self.radius ** 2)

    def luas(self):
        return print(f"Luas Lingkaran dari hasil ", math.pi ,f" * {self.radius} ** 2 = {self.hitung_luas():.2f}")
    
def total_luas(total_l):
    return sum(bentuk.hitung_luas() for bentuk in total_l)
 
def semua_luas(semua_l):
    for item in semua_l:
        item.luas()

class Segitiga:
    def __init__(self, alas, tinggi):
        self.alas = alas
        self.tinggi = tinggi

    def hitung_luas(self):
        return (self.alas * self.tinggi) / 2

    def luas(self):
        return print(f"Luas Segitiga dari hasil ( {self.alas} * {self.tinggi} ) / 2 = {self.hitung_luas():.2f}")

daftar_bangun = [
    PersegiPanjang(4,5),
    Lingkaran(3),
    Segitiga(6,4)
]

semua_luas(daftar_bangun)
print(f"Total luas: {total_luas(daftar_bangun):.2f}")