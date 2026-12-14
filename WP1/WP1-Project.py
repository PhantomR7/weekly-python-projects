class Produk:
    def __init__(self, kode: str, nama:str, harga: float):
        self.kode = kode
        self.nama = nama
        self.__harga = 0.0
        self.harga = harga  # Menggunakan setter untuk validasi harga

    @property
    def harga(self) -> float:
        return self.__harga 

    @harga.setter
    def harga(self, nilai: float):
        if nilai <= 0:
            raise ValueError("Harga harus lebih besar dari 0.")
        self.__harga = nilai

    def info(self) -> str:
        return f"[{self.kode}] {self.nama} - Rp{self.__harga:,.0f}"

class ProdukElektronik(Produk):
    def __init__(self, kode: str, nama: str, harga: float, garansi_bulan: int):
        super().__init__(kode,nama,harga)
        self.garansi_bulan = garansi_bulan

    def info(self) -> str:
        return f"{super().info()} | Garansi: {self.garansi_bulan} bulan"

class ProdukMakanan(Produk):
    def __init__(self, kode: str, nama: str, harga: float, kadaluwarsa: str):
        super().__init__(kode,nama,harga)
        self.kadaluwarsa = kadaluwarsa

    def info(self) -> str:
        return f"{super().info()} | Exp: {self.kadaluwarsa}"

class GudangManager:
    def __init__(self):
        self.__daftar_produk = []

    def tambah_produk(self, item: Produk):
        self.__daftar_produk.append(item)

    def tampilkan_semua(self):
        if not self.__daftar_produk:
            print("Gudang Masih Kosong")
            return
        for item in self.__daftar_produk:
            print(item.info())

def jalankan_cli():
    gudang = GudangManager()
    while True:
        print("\n1. Tambahkan elektronik |2. Tambahkan Makanan | 3. Lihat Daftar | 4. Keluar")
        pilihan = input("Pilih menu: ").strip()
        if pilihan == "1":
            try:
                kode = input("Kode: ")
                nama = input("Nama: ")
                harga = float(input("Harga: "))
                garansi = int(input("Garansi(bulan): "))
                gudang.tambah_produk(ProdukElektronik(kode,nama,harga,garansi))
                print("Produk Elektronik Berhasil Di tambahkan!")
            except ValueError as err:
                print(f"input tidak valid: {err}")
        elif pilihan == "2":
            try:
                kode = input("Kode: ")
                nama = input("Nama: ")
                harga = float(input("Harga: "))
                kadaluwarsa = input("Kadaluwarsa : ")
                gudang.tambah_produk(ProdukMakanan(kode,nama,harga,kadaluwarsa))
                print("Produk Makanan Berhasil Di tambahkan!")
            except ValueError as err:
                print(f"input tidak valid: {err}")
        elif pilihan == "3":
            gudang.tampilkan_semua()
        elif pilihan == "4":
            break

jalankan_cli()