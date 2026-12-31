# Question 5. Trace calls and returns.
# The function show is given. Do not change it.
# Write the printed lines in answers.json.


def show(n):
    if n == 0:
        print("stop")
        return
    print("call", n)
    show(n - 1)
    print("back", n)


def main():
    print("Choose the quiz answers in answers.json.")


if __name__ == "__main__":
    main()
