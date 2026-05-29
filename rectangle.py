from shape import Shape


class Rectangle(Shape):
    def __init__(self, shape_id, shape_type, width, height):
        super().__init__(shape_id, shape_type)
        self.width = width
        self.height = height

    def get_area(self):
        return self.width * self.height

    def get_perimeter(self):
        return 2 * (self.width + self.height)

    def __repr__(self):
        return f"[{self.shape_id}] {self.__class__.__name__}: width - {self.width}. height - {self.height}, area - {round(self.get_area(),2)}, perimeter - {round(self.get_perimeter(),2)}"

    def to_dict(self):
        return {"id": self.shape_id, "type": self.shape_type, "width": self.width, "height": self.height}
