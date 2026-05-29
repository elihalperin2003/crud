from shape_manager import ShapeManager
from rectangle import Rectangle
from circle import Circle
from hexagon import Hexagon
from square import Square
from triangle import Traingle

menu = "\nMenu:\n1. Add shape\n2. Show all shapes\n3. Update shape\n4. Delete shape\n5. Exit"
dct_shapes = {"Rectangle": Rectangle, "Circle": Circle, "Hexagon": Hexagon, "Square": Square, "Traingle": Traingle}


def create():
    correct_input = False
    while not correct_input:
        shape_type_input = input("Enter shape type: ")
        shape_type_input = shape_type_input.capitalize()
        if shape_type_input in dct_shapes.keys():
            correct_input = True
        else:
            print("Try again")

    if shape_type_input == "Rectangle":
        while True:
            try:
                width = int(input("Enter width: "))
                height = int(input("Enter height: "))
                parmeter = (Rectangle, width, height)
                break
            except ValueError:
                print("Enter numbres!")
                continue
    elif shape_type_input == "Circle":
        while True:
            try:
                radius = int(input("Enter radius: "))
                parmeter = (Circle, radius)
                break
            except ValueError:
                print("Enter numbres!")
                continue
    elif shape_type_input == "Hexagon":
        while True:
            try:
                side = int(input("Enter side: "))
                parmeter = (Hexagon, side)
                break
            except ValueError:
                print("Enter numbres!")
                continue
    elif shape_type_input == "Square":
        while True:
            try:
                width = int(input("Enter width: "))
                height = int(input("Enter height: "))
                parmeter = (Square, width, height)
                break
            except ValueError:
                print("Enter numbres!")
                continue
    elif shape_type_input == "Traingle":
        while True:
            try:
                base = int(input("Enter base: "))
                height = int(input("Enter height: "))
                side_a = int(input("Enter side a: "))
                side_b = int(input("Enter side b: "))
                side_c = int(input("Enter side c: "))
                parmeter = (Traingle, base, height, side_a, side_b, side_c)
                break
            except ValueError:
                print("Enter numbres!")
                continue
    return parmeter


def main():
    system_in_action = True
    while system_in_action:
        manager = ShapeManager(dct_shapes)
        print(menu)
        num = input("Enter choise: ")
        if num == "1":
            manager.create_shape(*create())
        elif num == "2":
            manager.get_all_shapes()
        elif num == "3":
            _id = int(input("Enter id: "))
            manager.update_shape(_id, *create())
        elif num == "4":
            _id = int(input("Enter id: "))
            manager.delete_shape(_id)
        elif num == "5":
            print("goodbye")
            system_in_action = False
        else:
            print("Try again")
            continue


if __name__ == "__main__":
    main()
