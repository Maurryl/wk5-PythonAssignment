# Assignment 1: Design Your Own Class with Inheritance

class Smartphone:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}...")

    def info(self):
        print(f"Brand: {self.brand}, Model: {self.model}, Price: ${self.price}")


class GamingPhone(Smartphone):  # Inheritance
    def __init__(self, brand, model, price, cooling_system):
        super().__init__(brand, model, price)
        self.cooling_system = cooling_system

    def info(self):
        super().info()
        print(f"Cooling System: {self.cooling_system}")

    def play_game(self, game):
        print(f"Playing {game} on {self.brand} {self.model} with {self.cooling_system} cooling.")


# Activity 2: Polymorphism Challenge

class Vehicle:
    def move(self):
        pass


class Car(Vehicle):
    def move(self):
        print("Driving")


class Plane(Vehicle):
    def move(self):
        print("Flying")


class Boat(Vehicle):
    def move(self):
        print("Sailing")


# ---- TESTING ----

# Assignment 1 test
phone1 = Smartphone("Samsung", "S23", 999)
phone2 = GamingPhone("Asus", "ROG Phone 7", 1299, "Liquid Cooling")

phone1.info()
phone1.call("123-456-789")

print()
phone2.info()
phone2.play_game("Call of Duty Mobile")

print("\n--- Polymorphism Demo ---")
vehicles = [Car(), Plane(), Boat()]
for v in vehicles:
    v.move()
