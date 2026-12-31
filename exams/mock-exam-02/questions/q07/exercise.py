# Question 7. Trace a shifted match score.
# The functions below are given. Do not change them.
# Write your answers in answers.json.


def shift_score(left, right):
    score = 0
    index = 0
    while index + 1 < len(left) and index < len(right):
        if left[index + 1] == right[index]:
            score += 1
        index += 1
    return score


def relay_ok(words):
    for index in range(len(words) - 1):
        if shift_score(words[index], words[index + 1]) < 2:
            return False
    return True
