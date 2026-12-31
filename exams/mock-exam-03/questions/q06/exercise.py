# Question 6. Studio recording sessions.
# Write the Session constructor, Studio.minutes_for_kind, and print_busiest_city.
# Keep the class names and the attribute names.
# Remove raise NotImplementedError when you write each part.


class Session:
    def __init__(self, artist, minutes, kind):
        raise NotImplementedError


class Studio:
    def __init__(self, studio_id, city):
        self.studio_id = studio_id
        self.city = city
        self.sessions = []

    def minutes_for_kind(self, kind):
        raise NotImplementedError


def print_busiest_city(studios, kind):
    raise NotImplementedError


def main():
    studio = Studio(1, "haifa")
    studio.sessions = [Session("Dana", 45, "T"), Session("Noam", 30, "R")]
    print(studio.minutes_for_kind("T"))
    print_busiest_city([studio], "T")


if __name__ == "__main__":
    main()
