def count_positive_from(values, index):
    if index == len(values):
        return 0
    if values[index] > 0:
        return 1 + count_positive_from(values, index + 1)
    return count_positive_from(values, index + 1)
