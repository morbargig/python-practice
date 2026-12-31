def scan(values, target, index):
    if index == len(values):
        return -1
    if values[index] == target:
        return index
    return scan(values, target, index + 1)
