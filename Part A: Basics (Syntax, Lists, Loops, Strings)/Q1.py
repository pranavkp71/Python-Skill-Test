# Write a program to reverse a string without using slicing.

class Reverse_without_slicing:
    def reverse(self, string):
        lenght = len(string)
        print(string[lenght-1])

obj = Reverse_without_slicing()
obj.reverse("Pranav")

....