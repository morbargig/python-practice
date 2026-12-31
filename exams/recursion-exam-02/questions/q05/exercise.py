# Question 5. Count values with odd digits.
# The functions odd_digits_from and all_odd_digits are given. Do not change them.
# Write count_all_odd. Use recursion. Do not use a loop in count_all_odd.
# Remove raise NotImplementedError when you write count_all_odd.


def odd_digits_from(n):
    if n == 0:
        return True
    if (n % 10) % 2 == 0:
        return False
    return odd_digits_from(n // 10)


def all_odd_digits(n):
    if n < 0:
        return False
    if n == 0:
        return False
    return odd_digits_from(n)


def count_all_odd(values, index=0):
    raise NotImplementedError


def main():
    print(count_all_odd([135, 12, 7, 20, 9]))


if __name__ == "__main__":
    main()
