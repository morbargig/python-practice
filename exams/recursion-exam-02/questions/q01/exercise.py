# Question 1. Trace odd digits with a helper.
# The functions odd_digits_from and all_odd_digits are given. Do not change them.
# Choose the quiz answers in answers.json.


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


def main():
    print("Choose the quiz answers in answers.json.")


if __name__ == "__main__":
    main()
