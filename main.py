class Shape:
    def __init__(self, name="Generic Shape"):
        self.name = name

    def area(self):
        raise NotImplementedError("Subclasses must implement this method")

    def perimeter(self):
        raise NotImplementedError("Subclasses must implement this method")
class Rectangle(Shape):
    def __init__(self, width, height):
        super().__init__("Rectangle")
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height
    def perimeter(self):
        return 2 * (self.width + self.height)
class Square(Rectangle):

    def __init__(self, side):
        super().__init__(side, side)
        self.name = "Square"

rectangle = Rectangle(width=10, height=5)
square = Square(side=7)


print(f"{rectangle.name} - Width: {rectangle.width}, Height: {rectangle.height}")
print(f"Area: {rectangle.area()}")
print(f"Perimeter: {rectangle.perimeter()}\n")

print(f"{square.name} - Side: {square.width}")
print(f"Area: {square.area()}")
print(f"Perimeter: {square.perimeter()}")