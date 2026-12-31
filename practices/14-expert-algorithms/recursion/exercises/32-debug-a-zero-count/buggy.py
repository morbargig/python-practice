# Buggy program for py.m14.rec.d04
# Read this file. Write the fix in exercise.py.


def count_zeros(values, index):
    if index == len(values):
        return 0
    if values[index] != 0:
        return 1 + count_zeros(values, index + 1)
    return count_zeros(values, index + 1)


def main():
    n = int(input())
    values = []
    count = 0
    while count < n:
        values.append(int(input()))
        count = count + 1
    print(count_zeros(values, 0))


if __name__ == "__main__":
    main()
