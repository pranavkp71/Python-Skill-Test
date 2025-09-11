# Write code that asks the user for a number and prints its reciprocal. Handle the case if the user enters 0 or a non-number.




try:
    N = int(input("Enter a number: "))
    print(f"1/{N}")
except ValueError:
    print("Error: Cannot divide by zero.")
except ValueError:
    print("Error: Invalid input. Please enter an integer.")