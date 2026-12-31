# Buggy program for py.m14.rec.d01
# Read this file. Write the fix in exercise.py.


def down(n):
    print(n)
    down(n - 1)


def main():
    n = int(input())
    down(n)


if __name__ == "__main__":
    main()
