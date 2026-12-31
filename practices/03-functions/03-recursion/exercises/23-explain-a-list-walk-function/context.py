def analyze(values, index):
    if index + 1 >= len(values):
        return 0
    if values[index] == values[index + 1]:
        return 1 + analyze(values, index + 1)
    return analyze(values, index + 1)
