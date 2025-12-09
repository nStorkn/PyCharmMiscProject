#Define a class attribute”color” with a default value white. I.e., Every Vehicle should be white.

class Vehicle:
    color = "White"
    def __init__(self, name, max_speed, mileage):
        self.name = name
        self.max_speed = max_speed
        self.mileage = mileage

class Bus(Vehicle):
    pass

class Car(Vehicle):
    pass

bus1 = Bus("Żuk", 180, 130000)
auto1 = Car("Audi A5", 250, 100000)

print(f"{bus1.color}, {bus1.name}, Speed: {bus1.max_speed}, Mileage: {bus1.mileage}")
print(f"{auto1.color}, {auto1.name}, Speed: {auto1.max_speed}, Mileage: {auto1.mileage}")