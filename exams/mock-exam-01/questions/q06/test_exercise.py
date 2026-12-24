from pathlib import Path

from tests.exam_support import (
    bare_object,
    expect_construct_attrs,
    expect_exam_print,
    expect_method_return,
    run_exam_command,
    unpack,
)
from tests.support import ReturnedValueMismatch

EXERCISE = Path(__file__).resolve().parent


def test_rental_constructor():
    expect_construct_attrs(
        EXERCISE,
        "Rental",
        ("Dana", 2.5, "E"),
        {"rider": "Dana", "hours": 2.5, "bike_kind": "E"},
    )
    expect_construct_attrs(
        EXERCISE,
        "Rental",
        ("Noam", 0, "C"),
        {"rider": "Noam", "hours": 1.0, "bike_kind": "C"},
    )
    expect_construct_attrs(
        EXERCISE,
        "Rental",
        ("Gal", 3.0, "Z"),
        {"rider": "Gal", "hours": 3.0, "bike_kind": "C"},
    )
    expect_construct_attrs(
        EXERCISE,
        "Rental",
        ("Tal", -4, "K"),
        {"rider": "Tal", "hours": 1.0, "bike_kind": "K"},
    )


def test_hours_for_kind():
    rentals = [
        bare_object("Rental", {"rider": "Dana", "hours": 2.5, "bike_kind": "E"}),
        bare_object("Rental", {"rider": "Noam", "hours": 1.0, "bike_kind": "C"}),
        bare_object("Rental", {"rider": "Gal", "hours": 3.0, "bike_kind": "E"}),
    ]
    expect_method_return(
        EXERCISE,
        "Station",
        (4, "north"),
        "hours_for_kind",
        ("E",),
        5.5,
        attrs={"rentals": rentals},
    )
    _expect_hours("K", rentals, 0)
    _expect_hours("C", [], 0)


def _expect_hours(kind, rentals, expected):
    report = run_exam_command(
        EXERCISE,
        {
            "op": "method",
            "class": "Station",
            "construct_args": [4, "north"],
            "attrs": {"rentals": rentals},
            "method": "hours_for_kind",
            "args": [kind],
            "read_attrs": [],
        },
    )
    if report.get("status") == "not_finished":
        raise AssertionError("The exercise is not finished. Write the function named in the exercise.")
    if report.get("status") != "ok":
        raise AssertionError(report.get("error") or "hours_for_kind did not return a value.")
    actual = unpack(report.get("result"))
    if actual != expected:
        raise ReturnedValueMismatch(
            "The returned value does not match.\n"
            f"Expected: {expected!r}\n"
            f"Got: {actual!r} ({type(actual).__name__})"
        )


def test_print_busiest_district():
    north = bare_object(
        "Station",
        {
            "station_id": 1,
            "district": "north",
            "rentals": [
                bare_object("Rental", {"rider": "Dana", "hours": 2.0, "bike_kind": "E"}),
            ],
        },
    )
    south = bare_object(
        "Station",
        {
            "station_id": 2,
            "district": "south",
            "rentals": [
                bare_object("Rental", {"rider": "Noam", "hours": 5.0, "bike_kind": "E"}),
                bare_object("Rental", {"rider": "Gal", "hours": 1.0, "bike_kind": "C"}),
            ],
        },
    )
    east = bare_object(
        "Station",
        {
            "station_id": 3,
            "district": "east",
            "rentals": [
                bare_object("Rental", {"rider": "Tal", "hours": 4.0, "bike_kind": "C"}),
            ],
        },
    )
    expect_exam_print(EXERCISE, "print_busiest_district", ([north, south, east], "E"), "south\n")
    expect_exam_print(EXERCISE, "print_busiest_district", ([north, south, east], "C"), "east\n")
