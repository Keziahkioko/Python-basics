class BankAccount:
    def __init__(self,name,balance=0):
        self.name = name
        self.balance = balance

    def deposit(self,amount):
        self.balance += amount

    def withdraw(self,amount):
        if self.balance >= amount:
            self.balance -= amount
        else:
            print("You don't have enough money")

    def get_balance(self):
        return self.balance
#object
account1 = BankAccount("John",250)
account1.deposit(100)
account1.withdraw(50)
print("Balance", account1.get_balance())


