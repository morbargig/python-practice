# Question 5. Cold drops in a weather log.
# Each reading is a list [day, temperature].
# Write is_cold_drop and cold_drop_days.
# cold_drop_days must use is_cold_drop.
# Do not change the original log.
# Remove raise NotImplementedError when you write each function.


def is_cold_drop(log, k, limit):
    raise NotImplementedError


def cold_drop_days(log, limit):
    raise NotImplementedError


def main():
    log = [[1, 12], [2, 7], [3, 9], [4, 6]]
    print(is_cold_drop(log, 1, 8))
    print(cold_drop_days(log, 8))


if __name__ == "__main__":
    main()
