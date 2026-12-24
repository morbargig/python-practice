# Question 4. Clinic visit minutes.
# The Visit class is given. Do not change it.
# Write total_minutes and print_urgent_ids.
# Remove raise NotImplementedError when you write each function.


class Visit:
    def __init__(self, visit_id, clinic, minutes, priority):
        self.visit_id = visit_id
        self.clinic = clinic
        self.minutes = minutes
        self.priority = priority


def total_minutes(visits, clinic):
    raise NotImplementedError


def print_urgent_ids(visits, clinic, min_priority):
    raise NotImplementedError


def main():
    visits = [
        Visit(31, "north", 20, 2),
        Visit(32, "north", 45, 5),
        Visit(40, "south", 15, 4),
    ]
    print(total_minutes(visits, "north"))
    print_urgent_ids(visits, "north", 5)


if __name__ == "__main__":
    main()
