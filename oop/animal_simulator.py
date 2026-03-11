class Animal:
    def make_sound(self):
        pass


class Dog(Animal):
    def make_sound(self):
        print("Dog says: Woof!")


class Cat(Animal):
    def make_sound(self):
        print("Cat says: Meow!")


class Bird(Animal):
    def make_sound(self):
        print("Bird says: Chirp!")


animals = [Dog(), Cat(), Bird()]

for animal in animals:
    animal.make_sound()