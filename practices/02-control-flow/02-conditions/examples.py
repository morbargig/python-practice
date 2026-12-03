"""Conditions. These numbers are not the exercise tests."""


def show_sign():
    number = -3
    if number > 0:
        print("Positive")
    elif number < 0:
        print("Negative")
    else:
        print("Zero")


def show_score():
    score = 70
    if score >= 90:
        print("High")
    elif score >= 60:
        print("Pass")
    else:
        print("Low")


if __name__ == "__main__":
    show_sign()
    show_score()
