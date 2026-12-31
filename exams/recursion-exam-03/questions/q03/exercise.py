# Question 3. Reverse a range with two indexes.
# The function reverse_range is given. Do not change it.
# Choose the quiz answers in answers.json.


def reverse_range(values, left, right):
    if left >= right:
        return
    values[left], values[right] = values[right], values[left]
    reverse_range(values, left + 1, right - 1)


def main():
    print("Choose the quiz answers in answers.json.")


if __name__ == "__main__":
    main()
