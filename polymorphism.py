class Vehicle:
    def move(self):
        pass  # placeholder for child classes

class Car(Vehicle):
    def move(self):
        print("Driving 🚗")

class Bike(Vehicle):
    def move(self):
        print("Cycling 🚴")

class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")

# Polymorphism in action
vehicles = [Car(), Bike(), Plane()]

for v in vehicles:
    v.move()   # Each class has its own version of move()
