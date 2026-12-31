# Question 2. Trace a positive count.
# The function count_positive_from is given. Do not change it.
# Write the trace in answer.md.


def count_positive_from(values, index):
    if index == len(values):
        return 0
    if values[index] > 0:
        return 1 + count_positive_from(values, index + 1)
    return count_positive_from(values, index + 1)


def main():
    print("Write the trace in answer.md.")


if __name__ == "__main__":
    main()
