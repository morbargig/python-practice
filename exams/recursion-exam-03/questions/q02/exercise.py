# Question 2. Smallest wide-gap value.
# The functions gap_from, is_wide_gap, and smallest_wide are given. Do not change them.
# Choose the quiz answers in answers.json.


def gap_from(n, prev):
    if n == 0:
        return True
    last = n % 10
    gap = last - prev
    if gap < 0:
        gap = -gap
    if gap < 2:
        return False
    return gap_from(n // 10, last)


def is_wide_gap(num):
    if num < 10:
        return False
    return gap_from(num // 10, num % 10)


def smallest_wide(values, index=0):
    if index == len(values):
        return -1
    rest = smallest_wide(values, index + 1)
    current = values[index]
    if not is_wide_gap(current):
        return rest
    if rest == -1 or current < rest:
        return current
    return rest


def main():
    print("Choose the quiz answers in answers.json.")


if __name__ == "__main__":
    main()
