# Question 4. Write a recursive all-values check.
# The functions gap_from and is_wide_gap are given. Do not change them.
# Write all_wide_gap. Use recursion. Do not use a loop in all_wide_gap.
# Remove raise NotImplementedError when you write all_wide_gap.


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


def all_wide_gap(values, index=0):
    raise NotImplementedError


def main():
    print(all_wide_gap([13, 24, 135]))


if __name__ == "__main__":
    main()
