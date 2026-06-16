class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited: {amount}")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"Withdrawn: {amount}")
        else:
            print("Insufficient funds!")

    def get_balance(self):
        print(f"Balance: {self.balance}")

acc = BankAccount("Dushan", 1000)
acc.deposit(500)       # Deposited: 500  → balance: 1500
acc.withdraw(200)      # Withdrawn: 200  → balance: 1300
acc.withdraw(2000)     # Insufficient funds!
acc.get_balance()      # Balance: 1300