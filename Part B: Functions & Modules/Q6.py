# Write a function is_prime(n) that returns True if n is a prime number.

def is_prime(n):
    if n > 1 and n % 2 != 0:
        print("True")
    
is_prime(5)