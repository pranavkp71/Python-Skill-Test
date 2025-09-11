# Extend the Car class to an ElectricCar class with an extra attribute battery_capacity.


class Car:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year
    def display(self):
        print(f"Brand: {self.brand}, Year: {self.year}")

class ElectricCar(Car):
    def __init__(self, brand, year, battery_capacity):
        super().__init__(brand, year)
        self.battery_capacity = battery_capacity

    def display(self):
        super().display()
        print(f"Battery Capacity: {self.battery_capacity}")


car1 = ElectricCar("Tata", 2025, "45 kWh")
car1.display()