"""Nested loops. These numbers are not the exercise tests."""


def show_stars():
    for _row in range(1, 3):
        line = ""
        for _col in range(1, 4):
            line = line + "*"
        print(line)


if __name__ == "__main__":
    show_stars()
