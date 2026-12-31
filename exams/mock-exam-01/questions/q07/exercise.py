# Question 7. Trace a reverse window score.
# The functions below are given. Do not change them.
# Write your answers in answers.json.


def window_score(left, right):
    score = 0
    index = 0
    while index < len(left) and index < len(right):
        if left[index] == right[len(right) - 1 - index]:
            score += 1
        index += 1
    return score


def chain_ok(words):
    for index in range(len(words) - 1):
        if window_score(words[index], words[index + 1]) < 2:
            return False
    return True
