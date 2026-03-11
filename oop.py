"""
OOP organizes code using objects and classes
An object represents sth from the real world
Characteristics -
An object is an entity that has both attrinutes and procedures.
A class is a blueprint for an object.
- A class is a blueprint for an object.
- A class encupsulates data and methods togather.
- to define a class use the class
Student :
Attrinuted: Name,age,sex,course,adm_number
methods : process the data i.e. attributes

"""

class Student:
    # initializer: what sort of data should the object contain on creation
    # init
    # self is a keyword poinitg to the current object
    def __init__(self , name, course , adm_number):
        self.name = name
        self.course = course
        self.adm_number = adm_number
    
    #object methods
    # these are methods working on the object data
    def introduce(self):
        print(f"hello{self.name}")
        print(f"Your Admission no is {self.adm_number}")
        print(f"Enrolled to the{self.course}")

### to create an object , simply initialize with a variable reference
Student1 = Student("Jane", "Cybersecurity" , "26044")
###..... to create students via blueprint
# to access properties and methods simply use the dot notation
print(Student1.name) # attribute access
print(Student1.course)
# for the method access call the method as a function 
print(Student1.introduce())


class BankAccount:

    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Deposit successful")
        print("Current balance:", self.balance)


owner = input("Enter account owner: ")
balance = int(input("Enter starting balance: "))

account = BankAccount(owner, balance)

deposit_amount = int(input("Enter deposit amount: "))
account.deposit(deposit_amount)