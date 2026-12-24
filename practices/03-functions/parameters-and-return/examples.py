"""Parameters and return. These lines are not the exercise tests."""


def add(left, right):
    return left + right


def show(text):
    print(text)


def main():
    show("Start")
    total = add(2, 3)
    print(total)
    print(add(0, 0))


if __name__ == "__main__":
    main()
