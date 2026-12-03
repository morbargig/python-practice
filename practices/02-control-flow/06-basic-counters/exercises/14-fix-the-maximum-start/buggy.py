# Buggy program for py.m02.cnt.d01
# Read this file. Write the fix in exercise.py.


def main():
    count_of_values = int(input())
    largest = 0
    for _index in range(count_of_values):
        number = int(input())
        if number > largest:
            largest = number
    print(largest)


if __name__ == "__main__":
    main()
