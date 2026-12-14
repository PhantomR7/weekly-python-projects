#Melindungi Saldo dengan Enkapulasi private
class digitalWallet:
    def __init__(self, pemilik : str, saldo_awal: int):
        self.pemilik = pemilik 
        self._status = "Aktif"
        self.__saldo = saldo_awal

    def top_up(self,jumlah: int) -> None:
        if jumlah > 0 :
            self.__saldo += jumlah

    def cek_saldo(self) -> int:
        return self.__saldo



dompet = digitalWallet("Una Dev", 100000)

dompet.__saldo = 99999999
print(dompet.__saldo)  # Output: 99999999

dompet.top_up(50000)
print(dompet.cek_saldo())  # Output: 150000

dompet._status = "Diblokir"
print(dompet._status)  # Output: Diblokir

class bigWallet(digitalWallet):
    def laporan_keamanan(self):
        print(f"Status akun bisnis {self._status}")

        print(f"Saldo aman via getter : {self.cek_saldo()}")

bisnis = bigWallet("Una Dev", 100000)
bisnis.laporan_keamanan()


class BusinessWallet(digitalWallet):
    def __init__(self, pemilik: str, saldo_awal: int, limit_harian: int):
        super().__init__(pemilik, saldo_awal)
        self.limit_harian = limit_harian

    def top_up(self, jumlah: int) -> None:
        if jumlah <= self.limit_harian:
            super().top_up(jumlah)
        else:
            print("Gagal: Melebihi limit top-up harian bisnis.")

bisnis = BusinessWallet("Toko Maju", 100000, 50000)
bisnis.top_up(40000)  # Berhasil
print(bisnis.cek_saldo())  # Output: 130000