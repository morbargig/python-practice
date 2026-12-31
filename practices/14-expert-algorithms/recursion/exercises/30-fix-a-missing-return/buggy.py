# Buggy program for py.m14.rec.d02
# Read this file. Write the fix in exercise.py.


def add_to(n):
    if n == 0:
        return 0
    n + add_to(n - 1)


def main():
    n = int(input())
    print(add_to(n))


if __name__ == "__main__":
    main()
