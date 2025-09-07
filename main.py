class square:
    def __init__(self, side):
        self.side=side

    def area(self):
        print("My area is :", self.side**2)

class circle:
    def __init__(self, radius):
        self.radius=radius

    def area(self):
        print("My area is :", 3.14*self.radius*self.radius)

class triangle:
    def __init__(self, base, height):
        self.base=base
        self.height=height

    def area(self):
        print("My area is :", 0.5*self.base*self.height)

osquare=square(4)
ocircle=circle(6)
otriangle=triangle(5, 4)

for shape in (osquare, ocircle, otriangle):
    shape.area()

                        