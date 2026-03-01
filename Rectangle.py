# Name: Axel Hidrovo
# Course: CIS261
# Lab: Rectangle

class Rectangle:
    def __init__(self, height: int, width: int):
        self.height = height
        self.width = width

    def perimeter(self) -> int:
        return 2 * (self.height + self.width)

    def area(self) -> int:
        return self.height * self.width

    def print_rectangle(self) -> None:
        if self.height <= 0 or self.width <= 0:
            print("Cannot print a rectangle with zero or negative values.")
            return

        for row in range(1, self.height + 1):
            line = []
            for col in range(1, self.width + 1):
                is_border = (
                    row == 1 or row == self.height or col == 1 or col == self.width
                )
                line.append("*" if is_border else " ")
            print("".join(line))


def read_positive_int(prompt: str) -> int:
    while True:
        value_str = input(prompt).strip()
        try:
            value = int(value_str)
            if value <= 0:
                print("Please enter a whole number greater than 0.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def main() -> None:
    while True:
        print("Rectangle Calculator\n")

        height = read_positive_int("Height: ")
        width = read_positive_int("Width: ")

        rect = Rectangle(height, width)

        print(f"Perimeter: {rect.perimeter()}")
        print(f"Area: {rect.area()}")
        rect.print_rectangle()

        choice = input("Continue? (y/n): ").strip().lower()
        if choice != "y":
            break
        print()


if __name__ == "__main__":
    main()
