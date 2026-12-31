def check(values, index):
    if index + 1 >= len(values):
        return True
    if values[index] > values[index + 1]:
        return False
    return check(values, index + 1)
