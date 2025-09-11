# Build a simple calculator (functions: add, subtract, multiply, divide).

def calculator():
    try:
        num1 =int(input("Enter the first number: "))
        symbol = input("Enter the function: ")
        num2 = int(input("Enter the second number: "))
        
        if symbol == "+":
            print(f"Result: {num1 + num2}")
        elif symbol == "-":
            print(f"Result: {num1 - num2}")
        elif symbol == "*":
            print(f"Result: {num1 * num2}")
        elif symbol == "/":
            print(f"Result: {num1 / num2}")
        else:
            print("Invalid operation.")
    except ValueError:
        print("Error: Enter an integer")


calculator()