def count_big_digits(n):
    if n == 0:
        return 0
    add = 1 if n % 10 > 5 else 0
    return add + count_big_digits(n // 10)
