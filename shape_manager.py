import json


class ShapeManager:
    def __init__(self):
        self.shapes = []
        self.load_from_json()

    def create_shape(self, shape):
        dct = {}
        if self.shapes:
            dct["id"] = int(self.shapes[-1]["id"]) + 1
        else:
            dct["id"] = 0
        dct["type"] = shape
        for _property, value in self.__dict__.items():
            dct[_property] = value
        self.shapes.append(dct)
        self.save_to_json()

    def get_all_shapes(self):
        for shape in self.shapes:
            for _property, value in shape:
                print(f"{_property}: {value}")

    def update_shape(self, shape_id, new_data):
        pass

    def delete_shape(self, shape_id):
        pass

    def save_to_json(self):
        pass

    def load_from_json(self):
        pass
