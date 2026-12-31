# Exercise: py.m14.rec.c02
# The base case is already written.
# Write the missing recursive return.
# Do not change the base case.
# Do not use a loop. Do not use *.
# main already prints the returned value.


def triple_sum(n):
    if n == 0:
        return 0
    raise NotImplementedError


def main():
    n = int(input())
    print(triple_sum(n))


if __name__ == "__main__":
    main()
