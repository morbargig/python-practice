from pathlib import Path

from tests.exam_support import (
    bare_object,
    expect_construct_attrs,
    expect_method_print,
    expect_method_return,
    expect_methods,
    passenger,
    passenger_record,
)

EXERCISE = Path(__file__).resolve().parent


def test_cabin_methods():
    expect_construct_attrs(
        EXERCISE,
        "Cabin",
        ("C2", 2),
        {"code": "C2", "capacity": 2, "passengers": []},
    )
    expect_method_return(
        EXERCISE,
        "Cabin",
        ("C2", 2),
        "add_passenger",
        (passenger("Noa", "S"),),
        True,
        expected_attrs={"passengers": [passenger_record("Noa", "S")]},
    )
    expect_method_return(
        EXERCISE,
        "Cabin",
        ("C2", 2),
        "add_passenger",
        (passenger("Amit", "C"),),
        True,
        expected_attrs={"passengers": [passenger_record("Amit", "C")]},
    )
    expect_method_return(
        EXERCISE,
        "Cabin",
        ("C2", 1),
        "add_passenger",
        (passenger("Noa", "Z"),),
        False,
        expected_attrs={"passengers": []},
    )
    expect_methods(
        EXERCISE,
        "Cabin",
        ("C2", 2),
        [
            {"method": "add_passenger", "args": [passenger("Noa", "S")]},
            {"method": "add_passenger", "args": [passenger("Amit", "A")]},
        ],
        [True, True],
        expected_attrs={
            "passengers": [passenger_record("Noa", "S"), passenger_record("Amit", "A")]
        },
    )
    expect_method_return(
        EXERCISE,
        "Cabin",
        ("C2", 1),
        "add_passenger",
        (passenger("Amit", "A"),),
        False,
        attrs={"passengers": [passenger("Noa", "S")]},
        expected_attrs={"passengers": [passenger_record("Noa", "S")]},
    )
    expect_method_return(
        EXERCISE,
        "Cabin",
        ("C2", 2),
        "add_passenger",
        (passenger("Dana", "X"),),
        False,
        attrs={"passengers": [passenger("Noa", "S")]},
        expected_attrs={"passengers": [passenger_record("Noa", "S")]},
    )
    expect_method_return(
        EXERCISE,
        "Cabin",
        ("C2", 2),
        "is_night_cabin",
        (),
        False,
        attrs={"passengers": []},
    )
    night = [
        passenger("Noa", "S"),
        passenger("Amit", "S"),
        passenger("Dana", "S"),
        passenger("Gal", "C"),
    ]
    expect_method_return(
        EXERCISE,
        "Cabin",
        ("C2", 10),
        "is_night_cabin",
        (),
        True,
        attrs={"passengers": night},
    )
    not_night = [
        passenger("Noa", "S"),
        passenger("Dana", "A"),
        passenger("Gal", "C"),
    ]
    expect_method_return(
        EXERCISE,
        "Cabin",
        ("C2", 10),
        "is_night_cabin",
        (),
        False,
        attrs={"passengers": not_night},
    )
    half = [
        passenger("Noa", "S"),
        passenger("Gal", "A"),
    ]
    expect_method_return(
        EXERCISE,
        "Cabin",
        ("C2", 10),
        "is_night_cabin",
        (),
        False,
        attrs={"passengers": half},
    )
    two_seniors = [
        passenger("Amit", "S"),
        passenger("Dana", "S"),
        passenger("Noa", "A"),
    ]
    expect_method_return(
        EXERCISE,
        "Cabin",
        ("C2", 10),
        "is_night_cabin",
        (),
        True,
        attrs={"passengers": two_seniors},
    )


def test_ferry_methods():
    full = bare_object(
        "Cabin",
        {
            "code": "C2",
            "capacity": 1,
            "passengers": [passenger("Noa", "A")],
        },
    )
    open_cabin = bare_object(
        "Cabin",
        {
            "code": "C5",
            "capacity": 4,
            "passengers": [passenger("Amit", "C"), passenger("Dana", "A")],
        },
    )
    night = bare_object(
        "Cabin",
        {
            "code": "C8",
            "capacity": 8,
            "passengers": [
                passenger("Noa", "S"),
                passenger("Amit", "S"),
                passenger("Dana", "S"),
                passenger("Gal", "C"),
            ],
        },
    )
    expect_method_print(
        EXERCISE,
        "Ferry",
        ("Harbor",),
        "print_full_cabins",
        (),
        "C2\n",
        attrs={"cabins": [full, open_cabin, night]},
    )
    expect_method_return(
        EXERCISE,
        "Ferry",
        ("Harbor",),
        "night_cabin_codes",
        (),
        ["C8"],
        attrs={"cabins": [full, open_cabin, night]},
    )
    expect_method_return(
        EXERCISE,
        "Ferry",
        ("Harbor",),
        "night_cabin_codes",
        (),
        [],
        attrs={"cabins": [open_cabin]},
    )
