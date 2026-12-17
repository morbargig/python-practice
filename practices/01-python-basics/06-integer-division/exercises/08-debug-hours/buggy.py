# Buggy program for py.l01.d03
# Read this file. Write the fix in exercise.py.


def main():
    total = int(input())
    hours = total / 3600
    left = total % 3600
    minutes = left / 60
    seconds = left % 60
    print("hours", hours)
    print("minutes", minutes)
    print("seconds", seconds)


if __name__ == "__main__":
    main()
