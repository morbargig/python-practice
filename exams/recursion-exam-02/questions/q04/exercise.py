# Question 4. Explain a digit count.
# The function count_big_digits is given. Do not change it.
# Write the answers in answer.md.


def count_big_digits(n):
    if n == 0:
        return 0
    add = 1 if n % 10 > 5 else 0
    return add + count_big_digits(n // 10)


def main():
    print("Write the answers in answer.md.")


if __name__ == "__main__":
    main()
