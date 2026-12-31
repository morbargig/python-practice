# Question 4. Library loan days.
# The Loan class is given. Do not change it.
# Write total_days and print_late_ids.
# Remove raise NotImplementedError when you write each function.


class Loan:
    def __init__(self, loan_id, branch, days, late):
        self.loan_id = loan_id
        self.branch = branch
        self.days = days
        self.late = late


def total_days(loans, branch):
    raise NotImplementedError


def print_late_ids(loans, branch, min_late):
    raise NotImplementedError


def main():
    loans = [
        Loan(11, "east", 7, 0),
        Loan(12, "east", 14, 3),
        Loan(20, "west", 5, 2),
    ]
    print(total_days(loans, "east"))
    print_late_ids(loans, "east", 3)


if __name__ == "__main__":
    main()
