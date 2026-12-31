# Exercise: py.m14.rec.c01
# The recursive line is already written.
# Write the missing base case.
# Do not change the recursive line.
# main already prints the returned value.


def add_even(n):
    raise NotImplementedError
    return n + add_even(n - 2)


def main():
    n = int(input())
    print(add_even(n))


if __name__ == "__main__":
    main()
