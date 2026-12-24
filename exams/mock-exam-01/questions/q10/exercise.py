# Question 10. Falling numbers by recursion.
# The functions digit_gap, is_falling, and first_falling are given.
# Do not change them.
# Write all_falling. Use recursion. Do not use a loop in all_falling.
# Remove raise NotImplementedError when you write all_falling.


def digit_gap(num, prev):
    if num == 0:
        return True
    last = num % 10
    if last <= prev:
        return False
    return digit_gap(num // 10, last)


def is_falling(num):
    if num < 10:
        return False
    return digit_gap(num // 10, num % 10)


def first_falling(values, index=0):
    if index == len(values):
        return -1
    if is_falling(values[index]):
        return values[index]
    return first_falling(values, index + 1)


def all_falling(values):
    raise NotImplementedError


def main():
    print(is_falling(9521))
    print(first_falling([12, 41, 21, 9]))
    print(all_falling([21, 31, 10]))


if __name__ == "__main__":
    main()
