# Question 10. Level numbers by recursion.
# The functions same_from, is_level, and first_level are given.
# Do not change them.
# Write all_level. Use recursion. Do not use a loop in all_level.
# Remove raise NotImplementedError when you write all_level.


def same_from(num, prev):
    if num == 0:
        return True
    last = num % 10
    if last != prev:
        return False
    return same_from(num // 10, last)


def is_level(num):
    if num < 10:
        return False
    return same_from(num // 10, num % 10)


def first_level(values, index=0):
    if index == len(values):
        return -1
    if is_level(values[index]):
        return values[index]
    return first_level(values, index + 1)


def all_level(values):
    raise NotImplementedError


def main():
    print(all_level([22, 111]))


if __name__ == "__main__":
    main()
