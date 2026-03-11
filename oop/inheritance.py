"""
inheritance allows a class to reuse properties
and methods from another class


literally like children inheriting traits from
parents
"""
# animal is the parent class to be inherited from
class animal:
   def __init__(self,name,age):
       self.name = name
       self.age = age


   def speak(self):
       print("animal makes a sound")


   def eat(self):
       print(f"{self.name} is eating")
# class dog(animal) indicates the dog class is inheriting from
# the animal class
class dog(animal):
   def bark(self):
       print(f"{self.name} is barking")




dog1 = dog("rex",3)
print(dog1.name)
print(dog1.age)
dog1.eat()
dog1.speak()
dog1.bark()