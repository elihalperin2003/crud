import json


class ShapeManager:
    def __init__(self, dct_shapes):
        self.dct_shapes = dct_shapes
        self.shapes = []
        self.load_from_json()

    def create_shape(self, shape, *properties):
        if self.shapes:
            _id = int(self.shapes[-1].shape_id) + 1
        else:
            _id = 1
        _type = shape.__name__
        new_shape = shape(_id, _type, *properties)
        self.shapes.append(new_shape)
        self.save_to_json()
        print("The shape created successfull")

    def get_all_shapes(self):
        print("\nList: ")
        for shape in self.shapes:
            print(shape)

    def update_shape(self, shape_id, shape, *new_data):
        for sh in self.shapes:
            if int(sh.shape_id) == shape_id:
                _properties = [shape_id, shape.__name__, *new_data]
                ind = self.shapes.index(sh)
                new = shape(*_properties)
                self.shapes[ind] = new
                print(f"The ID {shape_id} changed successfully")
                break
        else:
            print(f"The ID {shape_id} is not exists")
        self.save_to_json()

    def delete_shape(self, shape_id):
        for shape in self.shapes:
            if int(shape.shape_id) == shape_id:
                self.shapes.remove(shape)
                print(f"The ID {shape_id} deleted successfully")
                break
        else:
            print(f"The ID {shape_id} is not exists")
        self.save_to_json()

    def save_to_json(self):
        to_lst = [s.to_dict() for s in self.shapes]
        with open("./05/crud/shapes.json", "w", encoding="utf-8") as f:
            json.dump(to_lst, f, indent=4)

    def load_from_json(self):
        self.shapes = []
        with open("./05/crud/shapes.json", "r", encoding="utf-8") as f:
            lst = json.load(f)
            for shape in lst:
                _properties = [_ for _ in shape.values()]
                self.shapes.append(self.dct_shapes[shape["type"]](*_properties))
