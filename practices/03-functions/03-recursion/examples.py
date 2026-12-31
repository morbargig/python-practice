"""Recursion. These lines are not the exercise tests."""


def countdown(n):
    if n <= 0:
        print("Done")
        return
    print(n)
    countdown(n - 1)


def sum_to_n(n):
    if n == 0:
        return 0
    return n + sum_to_n(n - 1)


def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)


def sum_list(values, index=0):
    if index == len(values):
        return 0
    return values[index] + sum_list(values, index + 1)


def mystery(n):
    if n == 0:
        return 0
    return n % 10 + mystery(n // 10)


def main():
    countdown(3)
    print(sum_to_n(3))
    print(factorial(4))
    print(sum_list([4, 7, 2]))
    print(mystery(246))


if __name__ == "__main__":
    main()
