# Question 4. Workshop seats.
# The Workshop class is given. Do not change it.
# Write total_taken and print_open_codes.
# Remove raise NotImplementedError when you write each function.


class Workshop:
    def __init__(self, code, topic, seats_taken, seats_total):
        self.code = code
        self.topic = topic
        self.seats_taken = seats_taken
        self.seats_total = seats_total


def total_taken(workshops, topic):
    raise NotImplementedError


def print_open_codes(workshops, topic, group_size):
    raise NotImplementedError


def main():
    workshops = [
        Workshop(11, "clay", 8, 12),
        Workshop(14, "clay", 10, 10),
        Workshop(20, "wood", 3, 9),
    ]
    print(total_taken(workshops, "clay"))
    print_open_codes(workshops, "clay", 3)


if __name__ == "__main__":
    main()
