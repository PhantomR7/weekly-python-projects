class SensorSuhu:
    def __init__(self, lokasi: str, suhu_Awal:float):
        self._lokasi = lokasi
        self.__celcius = 0.0
        self.celcius = suhu_Awal

    @property
    def celcius(self) -> float:
        return self.__celcius

    @property
    def fahrenheit(self) -> float:
        return (self.__celcius * 9 / 5) + 32

    @celcius.setter
    def celcius(self, nilai:float) -> None:
        if not(-40.0 <= nilai <= 125.0):
            raise ValueError("Suhu di luar rentang Operasional(-40c hingga 125c)")
        self.__celcius = nilai

sensor = SensorSuhu("Ruang Server" , 25.0)
sensor.celcius = 30.0
print(sensor.fahrenheit)
