# Parent class: holds common banking features
class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance  # kept private

    def deposit(self, amount):
        self.__balance = self.__balance + amount
        print(self.name, "deposited", amount)

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance = self.__balance - amount
            print(self.name, "withdrew", amount)
        else:
            print("Insufficient balance")

    def check_balance(self):
        print(self.name, "balance:", self.__balance)

    # Getter method: lets child classes safely read the private balance
    def get_balance(self):
        return self.__balance


# Child class: inherits deposit, withdraw, and check_balance from BankAccount
class SavingsAccount(BankAccount):
    # New method only for savings accounts
    def calculate_interest(self):
        interest = self.get_balance() * 0.05  # use parent's getter method (5% interest)
        print("Interest:", interest)
        return interest


# Create a savings account and use both inherited and new methods
savi = SavingsAccount("Ravi", 6000)
savi.deposit(1000)         # inherited from BankAccount
savi.calculate_interest()  # defined in SavingsAccount
savi.check_balance()       # inherited from BankAccount