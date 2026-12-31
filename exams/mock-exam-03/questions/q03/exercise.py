# Question 3. Trace a ridge check.
# The function is_ridge is given. Do not change it.
# Choose the quiz answers in answers.json.


def is_ridge(values):
    n = len(values)
    if n < 3:
        return False
    peak = 0
    index = 1
    while index < n:
        if values[index] > values[peak]:
            peak = index
        index += 1
    if peak == 0 or peak == n - 1:
        return False
    index = 1
    while index <= peak:
        if values[index] <= values[index - 1]:
            return False
        index += 1
    while index < n:
        if values[index] >= values[index - 1]:
            return False
        index += 1
    return True


def main():
    print("Choose the quiz answers in answers.json.")


if __name__ == "__main__":
    main()
