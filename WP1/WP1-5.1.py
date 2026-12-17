class vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def move(self):
        print("Move!")

class Car(vehicle):
    pass

class Boat(vehicle):
    def move(self):
        print("Sail!")

class Plane(vehicle):
    def move(self):
        print("Fly!")

def VehicleListed(self):
    for item in self:
        print(item.brand, item.model,)
        item.move()

VehicleList = [
    Car("Ford", "Mustang"),
    Boat("Ibiza", "Touring 20"),
    Plane("Boeing" , "747")
]

VehicleListed(VehicleList)