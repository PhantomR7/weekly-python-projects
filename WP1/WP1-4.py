class RekeningBank:
    def __init__(self, pemilik : str, saldo_awal: float):
        self.pemilik  = pemilik
        self.__saldo = 0.0
        self.saldo = saldo_awal

    @property
    def saldo(self) -> float:
        return self.__saldo

    @saldo.setter
    def saldo(self, nilai_baru: float) -> None:
        if nilai_baru < 0:
            raise ValueError("Saldo tidak boleh bernilai negatif")
        self.__saldo = nilai_baru

akun = RekeningBank("Rina", 100000)
print(akun._RekeningBank__saldo)
print(akun.saldo)
akun.saldo = 250000
# akun.saldo = -5000
# print(akun.__saldo)
