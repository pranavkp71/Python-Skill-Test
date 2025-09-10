# Write a program that prints the multiplication table of 7 (from 1 to 10).

class Multiplication:
    def multi(self, number):
        for i in range(1, 11):
            print(i * number)

num = Multiplication()
num.multi(7)

