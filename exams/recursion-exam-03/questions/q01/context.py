def gap_from(n, prev):
    if n == 0:
        return True
    last = n % 10
    gap = last - prev
    if gap < 0:
        gap = -gap
    if gap < 2:
        return False
    return gap_from(n // 10, last)


def is_wide_gap(num):
    if num < 10:
        return False
    return gap_from(num // 10, num % 10)
