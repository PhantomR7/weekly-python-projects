# class Produk:
#     def __init__(self, harga):
#         self.__harga = harga

#     def getHarga(self):
#         return self.__harga

#     def setHarga(self, value):
#         if value <= 0 :
#             raise ValueError("Angka tidak boleh < 0")
#         self.__harga += value

# Tv = Produk(100000)
# print(Tv.getHarga())

# Tv.setHarga(200000)
# print(Tv.getHarga())
# print("asd")

class produk:
    def __init__(self, harga):
        self.__harga = 0
        self.harga = harga

    @property
    def harga(self):
        return self.__harga

    @harga.setter
    def harga(self, Value):
        if Value <= 0 :
            raise ValueError("Harga tidak boleh lebih sedikit dari 0")
        self.__harga += Value

Radio = produk(100000)
print(Radio.harga)
Radio.harga = 100000
print(Radio.harga)