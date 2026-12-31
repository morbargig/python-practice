def all_positive(values, index=0):
    if index == len(values):
        return True
    if values[index] <= 0:
        return False
    return all_positive(values, index + 1)
