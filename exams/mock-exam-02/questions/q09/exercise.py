# Question 9. Ferry cabins.
# Passenger is given. Do not change it.
# Write the Cabin methods and the Ferry methods named in the question.
# Keep the class names and the attribute names.
# Remove raise NotImplementedError when you write each part.


class Passenger:
    def __init__(self, full_name, ticket):
        self.full_name = full_name
        self.ticket = ticket


class Cabin:
    def __init__(self, code, capacity):
        raise NotImplementedError

    def add_passenger(self, passenger):
        raise NotImplementedError

    def is_night_cabin(self):
        raise NotImplementedError


class Ferry:
    def __init__(self, name):
        self.name = name
        self.cabins = []

    def print_full_cabins(self):
        raise NotImplementedError

    def night_cabin_codes(self):
        raise NotImplementedError


def main():
    cabin = Cabin("C2", 2)
    print(cabin.add_passenger(Passenger("Noa", "S")))
    print(cabin.is_night_cabin())


if __name__ == "__main__":
    main()
