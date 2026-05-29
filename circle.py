import math
from shape import Shape


class Circle(Shape):
    def __init__(self, shape_id, shape_type, radius):
        super().__init__(shape_id, shape_type)
        self.radius = radius

    def get_area(self):
        return self.radius * math.pi

    def get_perimeter(self):
        return self.radius * 2 * math.pi

    def __repr__(self):
        return f"[{self.shape_id}] {self.__class__.__name__}: radius - {self.radius}, area - {round(self.get_area(),2)}, perimeter - {round(self.get_perimeter(),2)}"

    def to_dict(self):
        return {"id": self.shape_id, "type": self.shape_type, "radius": self.radius}
