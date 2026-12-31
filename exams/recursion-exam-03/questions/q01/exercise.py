# Question 1. Wide-gap numbers.
# The functions gap_from and is_wide_gap are given. Do not change them.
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


def main():
    print("Choose the quiz answers in answers.json.")


if __name__ == "__main__":
    main()
