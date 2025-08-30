class Shape:
    def area(self):
        print("Area not defined")

class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width
    def area(self):
        print("Rectangle Area:", self.length * self.width)

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        print("Circle Area:", 3.14 * self.radius * self.radius)

r = Rectangle(10, 5)
c = Circle(5)

r.area()
c.area()

# additon calculator

class Calculator:
    def add(self, a=0, b=0, c=0):
        return a + b + c

calc = Calculator()
print(calc.add(10, 5))        # two arguments
print(calc.add(10, 5, 15))    # three arguments
