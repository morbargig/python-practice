# Question 7. Trace a reverse pair score.
# The functions reverse_score and chain_ok are given. Do not change them.
# Choose the quiz answers in answers.json.


def reverse_score(left, right):
    score = 0
    index = 0
    while index < len(left) and index < len(right):
        if left[index] == right[len(right) - 1 - index]:
            score += 1
        index += 1
    return score


def chain_ok(words):
    for index in range(len(words) - 1):
        if reverse_score(words[index], words[index + 1]) < 2:
            return False
    return True


def main():
    print("Choose the quiz answers in answers.json.")


if __name__ == "__main__":
    main()
