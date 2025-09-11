# Write a class BankAccount with methods deposit, withdraw, and get_balance

class BankAccount:
    def __init__(self, balance=0):
        self.balance = balance
    
    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited: {amount}")
    
    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds")
        else:
            self.balance -= amount
            print(f"Withdrawn: {amount}")
    
    def get_balance(self):
        return self.balance


account = BankAccount(100)  
account.deposit(50)          
account.withdraw(30)         
print("Balance:", account.get_balance())