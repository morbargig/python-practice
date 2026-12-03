"""Counters. These numbers are not the exercise tests."""


def show_total():
    total = 0
    total = total + 1
    total = total + 2
    total = total + 3
    print(total)


def show_largest():
    largest = -5
    if -1 > largest:
        largest = -1
    if -3 > largest:
        largest = -3
    print(largest)


if __name__ == "__main__":
    show_total()
    show_largest()
