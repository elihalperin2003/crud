import math
from shape import Shape


class Hexagon(Shape):
    def __init__(self, shape_id, shape_type, side):
        super().__init__(shape_id, shape_type)
        self.side = side

    def get_area(self):
        return (3 * math.sqrt(3) * (self.side**2)) / 2

    def get_perimeter(self):
        return 6 * self.side

    def __repr__(self):
        return f"[{self.shape_id}] {self.__class__.__name__}: side - {self.side}, area - {round(self.get_area(),2)}, perimeter - {round(self.get_perimeter(),2)}"

    def to_dict(self):
        return {"id": self.shape_id, "type": self.shape_type, "side": self.side}
