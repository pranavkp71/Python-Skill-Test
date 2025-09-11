# Write a function is_prime(n) that returns True if n is a prime number.

def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True
    
print(is_prime(5))  
print(is_prime(9))   
print(is_prime(2))   
print(is_prime(1))