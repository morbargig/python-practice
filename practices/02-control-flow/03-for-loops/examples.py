"""For loops. These numbers are not the exercise tests."""


def show_forward():
    for number in range(1, 4):
        print(number)


def show_backward():
    for number in range(3, 0, -1):
        print(number)


if __name__ == "__main__":
    show_forward()
    show_backward()
