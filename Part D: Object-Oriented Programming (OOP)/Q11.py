# Create a class Car with attributes brand and year, and a method display() that prints them.

class Car:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year
    def display(self):
        print(f"Brand: {self.brand}, Model: {self.year}")

car1 = Car("Toyota", "Fortuner")

car1.display()
        
        