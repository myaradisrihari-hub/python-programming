class circle:
    def __init__(self, radius):
        self.radius= radius
    def area(self):
        print("Area of circle is:", 3.14 * self.radius ** 2)
    def perimeter(self):
        print("Perimeter of circle is:", 2 * 3.14 * self.radius)
c1=circle(21)
print(c1.radius)
c1.area()
c1.perimeter()