def start(n):
    return helper(n, 0)


def helper(n, total):
    if n == 0:
        return total
    digit = n % 10
    if digit % 2 == 0:
        return helper(n // 10, total + digit)
    return helper(n // 10, total)
