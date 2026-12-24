# Question 5. Score recoveries in a match log.
# Each reading is a list [round, score].
# Write is_recovery and recovery_rounds.
# recovery_rounds must use is_recovery.
# Do not change the original log.
# Remove raise NotImplementedError when you write each function.


def is_recovery(log, k, floor):
    raise NotImplementedError


def recovery_rounds(log, floor):
    raise NotImplementedError


def main():
    log = [[1, 40], [2, 55], [3, 48], [4, 62]]
    print(is_recovery(log, 1, 50))
    print(recovery_rounds(log, 50))


if __name__ == "__main__":
    main()
