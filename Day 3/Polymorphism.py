class Dog:
    def sound(self):
        print("Bark")

class Cat:
    def sound(self):
        print("Meow")

class Cow:
    def sound(self):
        print("Moo")

animals = [Dog(),Cat(),Cow()]  # List holding 3 different classes
for animal in animals:
    animal.sound()

# Polymorphism with inheritance: overriding a parent method

class Shape:
    def area(self):
        return 0

class Square(Shape):
    def __init__(self,side):
        self.side = side

    def area(self):
        return self.side ** 2

class Circle(Shape):
    def __init__(self,radius):
        self.radius = radius

    def area(self):
        return (3.1415 * self.radius**2)

shapes = [Square(5), Circle(2)]

for shape in shapes:
    print(f"{shape.__class__.__name__} area: {shape.area()}")