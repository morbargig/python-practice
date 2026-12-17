"""Integer division examples. These numbers are not the exercise tests."""


def show_seconds():
    total_seconds = 4000
    hours = total_seconds // 3600
    left = total_seconds % 3600
    mins = left // 60
    secs = left % 60
    print("hours", hours)
    print("minutes", mins)
    print("seconds", secs)


def show_coins():
    payment = 80
    price = 37
    change = payment - price
    tens = change // 10
    left_change = change % 10
    fives = left_change // 5
    ones = left_change % 5
    print("tens", tens)
    print("fives", fives)
    print("ones", ones)


def show_digits():
    print(83 // 10)
    print(83 % 10)


if __name__ == "__main__":
    show_seconds()
    show_coins()
    show_digits()
