class Shape:
    def area(self):
        pass

class Square(Shape):
    def area(self):
        print("Square area")

class Circle(Shape):
    def area(self):
        print("Circle area")

for s in (Square(), Circle()):
    s.area()                