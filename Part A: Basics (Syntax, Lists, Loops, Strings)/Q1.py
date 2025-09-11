# Write a program to reverse a string without using slicing.

class Reverse_without_slicing:
    def reverse(self, string):
        result = ""
        lenght = len(string)
        for i in range(lenght -1, -1, -1):
            result += string[i]
        return result

obj = Reverse_without_slicing()
print(obj.reverse("Pranav"))
