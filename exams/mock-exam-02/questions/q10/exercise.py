# Question 10. Step numbers by recursion.
# The functions digit_step, is_step, and first_step are given.
# Do not change them.
# Write all_step. Use recursion. Do not use a loop in all_step.
# Remove raise NotImplementedError when you write all_step.


def digit_step(num, prev):
    if num == 0:
        return True
    last = num % 10
    gap = last - prev
    if gap != 1 and gap != -1:
        return False
    return digit_step(num // 10, last)


def is_step(num):
    if num < 10:
        return False
    return digit_step(num // 10, num % 10)


def first_step(values, index=0):
    if index == len(values):
        return -1
    if is_step(values[index]):
        return values[index]
    return first_step(values, index + 1)


def all_step(values):
    raise NotImplementedError


def main():
    print(all_step([34, 45]))


if __name__ == "__main__":
    main()
