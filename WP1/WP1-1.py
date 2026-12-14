# # Status Pengguna

class ProfilPengguna:
    def __init__(self, username):
        self.username = username
        self.aktif = True

    def nonaktifkan(self):
        self.aktif = False

    def info_status(self):
        status = "Aktif" if self.aktif else "Nonaktif"
        return f"@{self.username} - Status: {status}"

user_1 = ProfilPengguna("Una Dev")
user_2 = ProfilPengguna("Rizky Ops")

user_1.nonaktifkan()

print(user_1.info_status())
print(user_2.info_status())

#//==//==//==//==//==//==//==//==//==//==//==//==#//==//==//==//==//==//==//==//==//==//==//==//==

#Storage management

class productStorage:
    def __init__(self, nama_produk, stok):
        self.nama_produk = nama_produk
        self.stok = stok

    def tambah_stok(self, jumlah):
        self.stok += jumlah

    def ambil_stok(self, jumlah):
        if jumlah <= self.stok:
            self.stok -= jumlah
            return True
        return False

laptop = productStorage("Asus", 12)
laptop.tambah_stok(10)
done = laptop.ambil_stok(8)
print(done)
print(laptop.stok)
