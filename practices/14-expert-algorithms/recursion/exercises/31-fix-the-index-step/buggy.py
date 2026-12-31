# Buggy program for py.m14.rec.d03
# Read this file. Write the fix in exercise.py.


def total(values, index):
    if index == len(values):
        return 0
    return values[index] + total(values, index)


def main():
    n = int(input())
    values = []
    count = 0
    while count < n:
        values.append(int(input()))
        count = count + 1
    print(total(values, 0))


if __name__ == "__main__":
    main()
