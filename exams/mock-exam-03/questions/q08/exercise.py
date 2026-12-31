# Question 8. Rim matrices.
# Write is_rim and fill_rim.
# fill_rim changes the matrix in place.
# Do not rely on chance. Guarantee the rim condition.
# Remove raise NotImplementedError when you write each function.


def is_rim(matrix):
    raise NotImplementedError


def fill_rim(matrix, low, high):
    raise NotImplementedError


def main():
    matrix = [
        [1, 1, 1],
        [1, 9, 1],
        [1, 1, 1],
    ]
    print(is_rim(matrix))


if __name__ == "__main__":
    main()
