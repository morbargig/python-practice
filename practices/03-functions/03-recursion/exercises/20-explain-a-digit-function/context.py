def check(n):
    if n < 10:
        return n
    last = n % 10
    rest = check(n // 10)
    if last > rest:
        return last
    return rest
