class Vehicale:
    def start(self):
        print("Vehicale started")

class Car(Vehicale):
    def  drive(self):
        print("Car driving")

class ElectircCar(Car):
    def charge(self):
        print("Car charging")

e = ElectircCar()
e.start()
e.drive()
e.charge()                       