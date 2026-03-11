"""
encapsulation means bundling data and methods that operate on that
data inside a class and controlling access to them.
i.e keep related things together and protect the data
"""
class bankaccount:
   def __init__(self,owner,balance):
       self.owner = owner
       self.__balance = balance # private variable __
# object method - always have a self parameter
   def deposit(self,amount):
       # balance
       self.__balance += int(amount)
       print(f"{self.owner} new balance = {self.balance}") 


## show balance
# private variables can only be accessed inside the class
   def show_balance(self):
       print("balance",self.__balance)
bankac1 = bankaccount("adira",100)
print(bankac1.show_balance())