"""Lists. These lines are not the exercise tests."""


def first_value(numbers):
    return numbers[0]


def main():
    numbers = [5, 1, 8]
    print(first_value(numbers))
    print(len(numbers))
    print(numbers[len(numbers) - 1])
    numbers[1] = 4
    print(numbers[1])
    kept = []
    for number in numbers:
        if number % 2 == 0:
            kept.append(number)
    print(len(kept))
    print(kept[0])


if __name__ == "__main__":
    main()
