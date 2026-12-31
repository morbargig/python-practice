# Exercise: py.m14.rec.c03
# start is already written.
# Write helper so that it counts negative elements.
# 0 is not less than 0.
# Use recursion in helper. Do not use a loop in helper.
# main already reads the list and prints the returned value.


def start(values):
    return helper(values, 0)


def helper(values, index):
    raise NotImplementedError


def main():
    n = int(input())
    values = []
    count = 0
    while count < n:
        values.append(int(input()))
        count = count + 1
    print(start(values))


if __name__ == "__main__":
    main()
