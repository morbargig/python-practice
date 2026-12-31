def first_above(values, limit, index=0):
    if index == len(values):
        return -1
    if values[index] > limit:
        return values[index]
    return first_above(values, limit, index + 1)
