# Question 9. Hotel rooms.
# Guest is given. Do not change it.
# Write the Room methods and the Hotel methods named in the question.
# Keep the class names and the attribute names.
# Remove raise NotImplementedError when you write each part.


class Guest:
    def __init__(self, full_name, kind):
        self.full_name = full_name
        self.kind = kind


class Room:
    def __init__(self, code, capacity):
        raise NotImplementedError

    def add_guest(self, guest):
        raise NotImplementedError

    def is_family_room(self):
        raise NotImplementedError


class Hotel:
    def __init__(self, name):
        self.name = name
        self.rooms = []

    def print_full_rooms(self):
        raise NotImplementedError

    def family_room_codes(self):
        raise NotImplementedError


def main():
    room = Room("R2", 2)
    print(room.add_guest(Guest("Noa", "C")))
    print(room.is_family_room())


if __name__ == "__main__":
    main()
