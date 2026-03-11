class BankAccount:

    def __init__(self, owner, balance):
        self.__owner = owner
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient funds")

    def check_balance(self):
        print("Balance:", self.__balance)


class SavingsAccount(BankAccount):

    def add_interest(self):
        interest = 0.05
        print("Interest added")


class CurrentAccount(BankAccount):

    def __init__(self, owner, balance, overdraft):
        super().__init__(owner, balance)
        self.overdraft = overdraft