# Extend the Car class to an ElectricCar class with an extra attribute battery_capacity.


class Car:
    def __init__(self, brand, year, battery_capacity):
        self.brand = brand
        self.year = year
        self.battery_capacity = battery_capacity
    def display(self):
        print(f"Brand: {self.brand}, Model: {self.year}, Battery Capacity: {self.battery_capacity}")


car1 = Car("Tata", "Nexon", "45 kWh")

car1.display()