"""Arithmetic examples. These numbers are not the exercise tests."""


def show_rectangle():
    length = 4
    width = 6
    print(length * width)


def show_minutes():
    minutes = 2
    print(minutes * 60)


def show_bill():
    price_one = 8
    count_one = 2
    price_two = 4
    count_two = 4
    print(price_one * count_one + price_two * count_two)


def show_average():
    a = 4
    b = 5
    c = 6
    average = (a + b + c) / 3
    print(f"{average:.2f}")


def show_precedence():
    print(2 + 3 * 4)
    print((2 + 3) * 4)


if __name__ == "__main__":
    show_rectangle()
    show_minutes()
    show_bill()
    show_average()
    show_precedence()
