""" 
python supports two types of programming
1. Procedural programming
2. Object Oriented Programming
"""

# PROCEDURAL PROGRAMMING
"""
Procedural programming means program runs step by step
Characteristics .
- code is organized into functions / procedures
- Data and logic are separate
- execution flows from top to bottom
""" 

## example of procedural programming
print ("Welcome to the shop")
# name , item , price , quantity
# input () : method allows us to coolect input from Client
name = input("enter customer name: ")
item = input ("enter item to purchase: ")
price = input("enter the item price: ")
quantity = input("eneter quantity: ")
total = int(price) * int(quantity)
print("/n---------RECEIPT-------")
print("customer: " , name)
print("item: ", item)
print(f"price {price} : Quantity {quantity}")
print("Total: ", total)

#PROCEDURAL PROGRAMMING USING FUNCTIONS
def get_user_data():
    name = input("input name: ")
    occupation = input("enter your occupation: ")
    return name , occupation
def display_message(name,occupation):
    print(f"Hi There  {name}")
    print(f"You Are A Professional {occupation}")

user_name, user_occupation = get_user_data
display_message(user_name,user_occupation)
