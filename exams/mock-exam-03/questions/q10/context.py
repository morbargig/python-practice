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
