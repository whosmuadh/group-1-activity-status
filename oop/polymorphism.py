"""
polymorphism simply means:different objects
respond to the same method in their way.
"""
class animal:
   def move(self):
       print("animal moves")


class dog(animal):
   def move(self):
       print("dog runs")


class bird(animal):
   def move(self):
       print("bird flies")


class fish(animal):
   def move(self):
       print("fish swims")


animals = [dog() , bird() , fish()]
for animal in animals:
   animal.move()       
