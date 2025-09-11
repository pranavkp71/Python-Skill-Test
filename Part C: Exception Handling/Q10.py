# Write code that asks the user for a number and prints its reciprocal. Handle the case if the user enters 0 or a non-number.

try:
    N = int(input("Enter a number: "))
    reciprocal = 1 / N
    print(f"The reciproca of {N} is {reciprocal}")
except ZeroDivisionError:
    print("Error: Cannot divide by zero.")
except ValueError:
    print("Error: Invalid input. Please enter an integer.")