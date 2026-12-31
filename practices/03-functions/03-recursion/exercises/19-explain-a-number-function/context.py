def process(n):
    if n < 10:
        return 1
    return 1 + process(n // 10)
