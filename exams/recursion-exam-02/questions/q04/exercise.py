# Question 4. Explain a digit count.
# The function count_big_digits is given. Do not change it.
# Choose the quiz answers in answers.json.


def count_big_digits(n):
    if n == 0:
        return 0
    add = 1 if n % 10 > 5 else 0
    return add + count_big_digits(n // 10)


def main():
    print("Choose the quiz answers in answers.json.")


if __name__ == "__main__":
    main()
