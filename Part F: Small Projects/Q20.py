# Build a “guess the number” game (computer picks random number, user keeps guessing until correct).

import random

random = random.randint(1,10)
print(random)

while True:
    Guess = input("Ente you guess: ")
    if Guess == random:
        print("Your guess is correct")
    else:
        print("Wrong, Try again")