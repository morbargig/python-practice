# Question 2. Search a list by recursion.
# The function first_above is given. Do not change it.
# Choose the quiz answers in answers.json.


def first_above(values, limit, index=0):
    if index == len(values):
        return -1
    if values[index] > limit:
        return values[index]
    return first_above(values, limit, index + 1)


def main():
    print("Choose the quiz answers in answers.json.")


if __name__ == "__main__":
    main()
