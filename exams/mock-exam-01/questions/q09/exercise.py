# Question 9. Museum exhibits.
# Visitor is given. Do not change it.
# Write the Exhibit methods and the Museum methods named in the question.
# Keep the class names and the attribute names.
# Remove raise NotImplementedError when you write each part.


class Visitor:
    def __init__(self, full_name, age):
        self.full_name = full_name
        self.age = age


class Exhibit:
    def __init__(self, title, min_age, capacity):
        raise NotImplementedError

    def add_visitor(self, visitor):
        raise NotImplementedError

    def is_family_exhibit(self):
        raise NotImplementedError


class Museum:
    def __init__(self, name):
        self.name = name
        self.exhibits = []

    def print_sold_out(self):
        raise NotImplementedError

    def family_exhibit_titles(self):
        raise NotImplementedError


def main():
    exhibit = Exhibit("Maps", 6, 2)
    print(exhibit.add_visitor(Visitor("Noa", 8)))
    print(exhibit.is_family_exhibit())


if __name__ == "__main__":
    main()
