# Demonstrate method overriding with an example.

class Animal:
    def sound(self):
        pass

class Dog(Animal):
    def sound(self):
        print("Bou")

dog = Dog()
dog.sound()