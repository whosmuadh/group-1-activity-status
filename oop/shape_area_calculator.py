import math

# Base Class
class Shape:
    def calculate_area(self):
        pass


# Circle Class
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def calculate_area(self):
        return math.pi * self.radius ** 2


# Rectangle Class
class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def calculate_area(self):
        return self.width * self.height


# Triangle Class
class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def calculate_area(self):
        return 0.5 * self.base * self.height


# Create objects
circle = Circle(7)
rectangle = Rectangle(5, 10)
triangle = Triangle(6, 4)

# Store in list
shapes = [circle, rectangle, triangle]

# Loop through shapes
for shape in shapes:
    print("Area:", shape.calculate_area())