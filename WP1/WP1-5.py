#Polymorphism
class EmailNotifikasi:
    def __init__(self, alamat, pesan):
        self.alamat  = alamat
        self.pesan = pesan

    def kirim(self):
        return f"Mengirimkan Email ke {self.alamat}: {self.pesan}"

class SMSNotifikasi:
    def __init__(self, No_Hp, pesan):
        self.No_HP = No_Hp
        self.pesan = pesan

    def kirim(self):
        return f"Mengirimkan SMS ke {self.No_HP}: {self.pesan}"

class PushNotifikasi:
    def __init__(self, device_id, pesan):
        self.device_id = device_id
        self.pesan = pesan

    def kirim(self):
        return f"Mengirimkan Push ke perangkat {self.device_id}: {self.pesan}"

def siarkan_notifikasi(daftar_notifikasi):
    for item in daftar_notifikasi:
        print(item.kirim())


antrean = [
    EmailNotifikasi("Budi@contoh.id", "Tagihan tersedia"),
    SMSNotifikasi("+08123456789", "Kode OTP: 7210"),
    PushNotifikasi("DEV-901", "Pesanan sedang dikirim")
]

siarkan_notifikasi(antrean)