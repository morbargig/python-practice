"""Defining functions. These lines are not the exercise tests."""


def print_tea():
    print("Tea")


def print_order():
    print_tea()
    print("Cup")


def main():
    print_order()
    print_order()


if __name__ == "__main__":
    main()
