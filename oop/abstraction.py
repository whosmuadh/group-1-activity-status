"""
abstraction means showing only whats necessary
showing only essential features while hiding whats complex
"""
class coffeemachine:
   # def __init__(): # constructors can be empty
       # pass


   def __boil_water(self):
       print("boiling water") # the __ indicates this is a private method


   def __brew_coffee(self):
       print("brewing coffee")


   def make_coffee(self):
       self.__boil_water()
       self.__brew_coffee()
       print("brew coffee")


machine = coffeemachine()
machine.make_coffee()  