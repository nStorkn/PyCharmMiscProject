# Create a child class Bus which wille inherit all of the variables and methods of the Vehicole class

class Vehicle:

    def __init__(self, name, max_speed, mileage):
        self.name = name
        self.max_speed = max_speed
        self.mileage = mileage

class Bus(Vehicle):
    pass

bus1 = Bus("Żuk", 180, 130000)
print(bus1.name, bus1.max_speed, bus1.mileage)