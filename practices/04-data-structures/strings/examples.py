"""Strings. These lines are not the exercise tests."""


def main():
    word = "code"
    print(word[0])
    print(len(word))
    print(word[len(word) - 1])
    built = ""
    for character in word:
        built = built + character
    print(built)


if __name__ == "__main__":
    main()
