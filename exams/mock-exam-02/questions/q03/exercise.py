# Question 3. Trace a wave check.
# The function below is given. Do not change it.
# Write your answers in answers.json.


def is_wave(values):
    n = len(values)
    if n < 3:
        return False
    index = 1
    up = values[1] > values[0]
    while index < n:
        if up:
            if values[index] <= values[index - 1]:
                return False
        else:
            if values[index] >= values[index - 1]:
                return False
        up = not up
        index += 1
    return True
