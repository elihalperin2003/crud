import math
from shape import Shape


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def get_area(self):
        return self.radius * math.pi

    def get_perimeter(self):
        return self.radius * 2 * math.pi

    def __repr__(self):
        return f"radius - {self.radius}"
