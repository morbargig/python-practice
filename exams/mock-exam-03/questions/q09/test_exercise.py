from pathlib import Path

from tests.exam_support import (
    bare_object,
    expect_construct_attrs,
    expect_method_print,
    expect_method_return,
    expect_methods,
)

EXERCISE = Path(__file__).resolve().parent


def guest(full_name, kind):
    return {
        "__type__": "object",
        "class": "Guest",
        "construct": True,
        "args": [full_name, kind],
        "attrs": {},
    }


def guest_record(full_name, kind):
    return {"__class__": "Guest", "full_name": full_name, "kind": kind}


def test_room_methods():
    expect_construct_attrs(
        EXERCISE,
        "Room",
        ("R2", 2),
        {"code": "R2", "capacity": 2, "guests": []},
    )
    expect_method_return(
        EXERCISE,
        "Room",
        ("R2", 2),
        "add_guest",
        (guest("Noa", "C"),),
        True,
        expected_attrs={"guests": [guest_record("Noa", "C")]},
    )
    expect_method_return(
        EXERCISE,
        "Room",
        ("R2", 1),
        "add_guest",
        (guest("Noa", "Z"),),
        False,
        expected_attrs={"guests": []},
    )
    expect_methods(
        EXERCISE,
        "Room",
        ("R2", 2),
        [
            {"method": "add_guest", "args": [guest("Noa", "C")]},
            {"method": "add_guest", "args": [guest("Amit", "A")]},
        ],
        [True, True],
        expected_attrs={"guests": [guest_record("Noa", "C"), guest_record("Amit", "A")]},
    )
    expect_method_return(
        EXERCISE,
        "Room",
        ("R2", 1),
        "add_guest",
        (guest("Amit", "A"),),
        False,
        attrs={"guests": [guest("Noa", "C")]},
        expected_attrs={"guests": [guest_record("Noa", "C")]},
    )
    expect_method_return(
        EXERCISE,
        "Room",
        ("R2", 2),
        "is_family_room",
        (),
        False,
        attrs={"guests": []},
    )
    family = [
        guest("Noa", "C"),
        guest("Amit", "C"),
        guest("Dana", "C"),
        guest("Gal", "A"),
    ]
    expect_method_return(
        EXERCISE,
        "Room",
        ("R2", 10),
        "is_family_room",
        (),
        True,
        attrs={"guests": family},
    )
    half = [
        guest("Noa", "C"),
        guest("Gal", "A"),
    ]
    expect_method_return(
        EXERCISE,
        "Room",
        ("R2", 10),
        "is_family_room",
        (),
        False,
        attrs={"guests": half},
    )


def test_hotel_methods():
    full = bare_object(
        "Room",
        {
            "code": "R2",
            "capacity": 1,
            "guests": [guest("Noa", "A")],
        },
    )
    open_room = bare_object(
        "Room",
        {
            "code": "R5",
            "capacity": 4,
            "guests": [guest("Amit", "C"), guest("Dana", "A")],
        },
    )
    family = bare_object(
        "Room",
        {
            "code": "R8",
            "capacity": 8,
            "guests": [
                guest("Noa", "C"),
                guest("Amit", "C"),
                guest("Dana", "C"),
                guest("Gal", "A"),
            ],
        },
    )
    expect_method_print(
        EXERCISE,
        "Hotel",
        ("Sea",),
        "print_full_rooms",
        (),
        "R2\n",
        attrs={"rooms": [full, open_room, family]},
    )
    expect_method_return(
        EXERCISE,
        "Hotel",
        ("Sea",),
        "family_room_codes",
        (),
        ["R8"],
        attrs={"rooms": [full, open_room, family]},
    )
    expect_method_return(
        EXERCISE,
        "Hotel",
        ("Sea",),
        "family_room_codes",
        (),
        [],
        attrs={"rooms": [open_room]},
    )
