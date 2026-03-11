# to output and display on terminal 
# print method
print("My name is Joseph!!")
# Python data types : nature of the data 
# joseph - text/strings - any character inside quotes 
# 100 = integer / whole number 
# 10.03 = float / double / decimal point numeric 
# true/false = boolean 
# empty = null 
# collections - groups of data 
# dict, set , tuples , lists = collections

## VARIABLES : container for storing data values 
# we use variables to reference information stored
# in python we use the equals to =  
# sign to create and assign values to variables
myName = "Joseph Mbugua"
print(myName)
# variables can be re-assigned(can undergo value change)
myName = "Jane Doe"
print(myName)
# variables references are not tied to the data type
myName  = 100
print(myName)

# Python program to swap two variables
# by introducing a new variable 
x = 5
y = 10
print(x)
print(y)
# when I print out x and y , x = 10 , y = 5 ?
temp = x
x = y
y = temp
print(x,y) 
## assign multiple values to multiple variables 
x,y,z = "Orange" , 90.09 , True
## python allows us to check the data type of a 
## variable 
# type(mention variable ref)
print(type(x))
print(type(y))
print(type(z))