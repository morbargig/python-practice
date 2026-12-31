# Question 3. Stop at the first non-positive value.
# The function all_positive is given. Do not change it.
# Write the answers in answer.md.


def all_positive(values, index=0):
    if index == len(values):
        return True
    if values[index] <= 0:
        return False
    return all_positive(values, index + 1)


def main():
    print("Write the answers in answer.md.")


if __name__ == "__main__":
    main()
