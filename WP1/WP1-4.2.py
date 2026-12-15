class AkunGame:
    def __init__(self, user: str, server:str, saldo_diamond: int):
        self.username = user
        self._server = server
        self.__saldo_diamond = saldo_diamond

    def cek_info_internal(self):
        print(" ")
        print(f"Public : {self.username}")
        print(f"Protected : {self._server}")
        print(f"Private : {self.__saldo_diamond}")
        print(" ")

class AkunVip(AkunGame):
    def fitur_vip(self):
        print(" ")
        print(f"Username VIP : {self.username}")
        print(f"Server VIP : {self._server}")
        print(" ")

player = AkunGame("PhantomR" , "Asia-1", 500)
playerVIP = AkunVip("Python", "Australia-3", 100)

print(player.username)
player.username = "Phantom"

# print(player._server)

player.cek_info_internal()
playerVIP.cek_info_internal()

playerVIP.fitur_vip()
