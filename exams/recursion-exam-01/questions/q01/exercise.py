# Question 1. Trace a digit product.
# The function digit_product is given. Do not change it.
# Choose the quiz answers in answers.json.


def digit_product(n):
    if n < 10:
        return n
    return (n % 10) * digit_product(n // 10)


def main():
    print("Choose the quiz answers in answers.json.")


if __name__ == "__main__":
    main()
