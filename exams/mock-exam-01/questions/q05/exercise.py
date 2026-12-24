# Question 5. Heat jumps in a weather log.
# Each reading is a list [day, temperature].
# Write is_heat_jump and heat_jump_days.
# heat_jump_days must use is_heat_jump.
# Do not change the original log.
# Remove raise NotImplementedError when you write each function.


def is_heat_jump(log, k, limit):
    raise NotImplementedError


def heat_jump_days(log, limit):
    raise NotImplementedError


def main():
    log = [[1, 20], [2, 21], [3, 26], [4, 25]]
    print(is_heat_jump(log, 2, 3))
    print(heat_jump_days(log, 3))


if __name__ == "__main__":
    main()
