def odd_digits_from(n):
    if n == 0:
        return True
    if (n % 10) % 2 == 0:
        return False
    return odd_digits_from(n // 10)


def all_odd_digits(n):
    if n < 0:
        return False
    if n == 0:
        return False
    return odd_digits_from(n)
