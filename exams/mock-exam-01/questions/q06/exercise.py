# Question 6. Bike rental stations.
# Write the Rental constructor, Station.hours_for_kind, and print_busiest_district.
# Keep the class names and the attribute names.
# Remove raise NotImplementedError when you write each part.


class Rental:
    def __init__(self, rider, hours, bike_kind):
        raise NotImplementedError


class Station:
    def __init__(self, station_id, district):
        self.station_id = station_id
        self.district = district
        self.rentals = []

    def hours_for_kind(self, kind):
        raise NotImplementedError


def print_busiest_district(stations, kind):
    raise NotImplementedError


def main():
    station = Station(1, "north")
    station.rentals = [Rental("Dana", 2.5, "E"), Rental("Noam", 1.0, "C")]
    print(station.hours_for_kind("E"))
    print_busiest_district([station], "E")


if __name__ == "__main__":
    main()
