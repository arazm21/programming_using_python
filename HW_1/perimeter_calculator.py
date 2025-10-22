def ask_inputs():
    while True:
        try:
            side_1 = float(input("input side number 1: "))
            side_2 = float(input("input side number 2: "))
            side_3 = float(input("input side number 3: "))
            return side_1, side_2, side_3
        except ValueError:
            print("Please enter valid numbers only.")


def check_triangle_validity(side_1, side_2, side_3):
    if side_1 <= 0 or side_2 <= 0 or side_3 <= 0:
        print("Sides must be strictly positive.")
        return False
    if (side_1 + side_2) <= side_3 or (side_3 + side_2) <= side_1 or (side_1 + side_3) <= side_2:
        print("These sides cannot form a triangle.")
        return False
    return True


def calculate_perimeter(side_1, side_2, side_3):
    return side_1 + side_2 + side_3


def calculate_area(side_1, side_2, side_3):
    s = calculate_perimeter(side_1, side_2, side_3) / 2
    return (s * (s - side_1) * (s - side_2) * (s - side_3)) ** 0.5


if __name__ == '__main__':
    side_1, side_2, side_3 = ask_inputs()

    while not check_triangle_validity(side_1, side_2, side_3):
        side_1, side_2, side_3 = ask_inputs()

    perimeter = calculate_perimeter(side_1, side_2, side_3)
    area = calculate_area(side_1, side_2, side_3)

    print(f"Perimeter: {perimeter}")
    print(f"Area: {area}")
