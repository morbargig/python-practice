def reverse_range(values, left, right):
    if left >= right:
        return
    values[left], values[right] = values[right], values[left]
    reverse_range(values, left + 1, right - 1)
