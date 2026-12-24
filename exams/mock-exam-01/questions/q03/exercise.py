# Question 3. Trace a valley check.
# The function below is given. Do not change it.
# Write your choices in quiz_answers.py.


def is_valley(values):
    n = len(values)
    if n < 3:
        return False
    index = 0
    while index + 1 < n and values[index] > values[index + 1]:
        index += 1
    if index == 0 or index == n - 1:
        return False
    while index + 1 < n and values[index] < values[index + 1]:
        index += 1
    return index == n - 1
