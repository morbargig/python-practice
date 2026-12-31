def is_ridge(values):
    n = len(values)
    if n < 3:
        return False
    peak = 0
    index = 1
    while index < n:
        if values[index] > values[peak]:
            peak = index
        index += 1
    if peak == 0 or peak == n - 1:
        return False
    index = 1
    while index <= peak:
        if values[index] <= values[index - 1]:
            return False
        index += 1
    while index < n:
        if values[index] >= values[index - 1]:
            return False
        index += 1
    return True
