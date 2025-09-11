# Build a “guess the number” game (computer picks random number, user keeps guessing until correct).

import random

random_number = random.randint(1,10)

while True:
    try:
        guess = int(input("Ente you guess (1-10): "))
        if guess == random_number:
            print("Your guess is correct")
            break
        else:
            print("Wrong, try again")
    except ValueError:
        print("Please enter a valid number")