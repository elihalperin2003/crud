from shape_manager import ShapeManager
from rectangle import Rectangle
from circle import Circle
from hexagon import Hexagon
from square import Square
from triangle import Traingle

dct_shapes = {"Rectangle": Rectangle, "Circle": Circle, "Hexagon": Hexagon, "Square": Square, "Traingle": Traingle}


def create():
    while True:
        shape_type_input = input("Enter shape type: ")
        shape_type_input = shape_type_input.capitalize()
        if shape_type_input in dct_shapes.keys():
            break
    if shape_type_input == "Rectangle":
        width = int(input("Enter width: "))
        height = int(input("Enter height: "))
        parmeter = (Rectangle, width, height)

    elif shape_type_input == "Circle":
        radius = int(input("Enter radius: "))
        parmeter = (Circle, radius)

    elif shape_type_input == "Hexagon":
        side = int(input("Enter side: "))
        parmeter = (Hexagon, side)

    elif shape_type_input == "Square":
        width = int(input("Enter width: "))
        height = int(input("Enter height: "))
        parmeter = (Square, width, height)

    elif shape_type_input == "Traingle":
        base = int(input("Enter base: "))
        height = int(input("Enter height: "))
        side_a = int(input("Enter side a: "))
        side_b = int(input("Enter side b: "))
        side_c = int(input("Enter side c: "))
        parmeter = (Traingle, base, height, side_a, side_b, side_c)
    return parmeter


def main():
    while True:
        manager = ShapeManager(dct_shapes)
        print("\nMenu:\n1. Add shape\n2. Show all shapes\n3. Update shape\n4. Delete shape\n5. Exit")
        num = input("Enter choise: ")
        if num not in "12345":
            exit("????????????")
        if num == "1":
            manager.create_shape(*create())
        if num == "2":
            manager.get_all_shapes()
        if num == "3":
            _id = int(input("Enter id: "))
            manager.update_shape(_id, *create())
        if num == "4":
            _id = int(input("Enter id: "))
            manager.delete_shape(_id)
        if num == "5":
            print("goodbye")
            break


if __name__ == "__main__":
    main()
