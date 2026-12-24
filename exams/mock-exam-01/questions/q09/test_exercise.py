from pathlib import Path

from tests.exam_support import (
    bare_object,
    expect_construct_attrs,
    expect_method_print,
    expect_method_return,
    visitor,
)

EXERCISE = Path(__file__).resolve().parent


def test_exhibit_methods():
    expect_construct_attrs(
        EXERCISE,
        "Exhibit",
        ("Maps", 6, 2),
        {"title": "Maps", "min_age": 6, "capacity": 2, "visitors": []},
    )
    expect_method_return(
        EXERCISE,
        "Exhibit",
        ("Maps", 6, 2),
        "add_visitor",
        (visitor("Noa", 8),),
        True,
        read_attrs=["visitors"],
    )
    expect_method_return(
        EXERCISE,
        "Exhibit",
        ("Maps", 6, 2),
        "add_visitor",
        (visitor("Noa", 6),),
        True,
    )
    expect_method_return(
        EXERCISE,
        "Exhibit",
        ("Maps", 6, 1),
        "add_visitor",
        (visitor("Noa", 5),),
        False,
    )
    expect_method_return(
        EXERCISE,
        "Exhibit",
        ("Maps", 6, 2),
        "is_family_exhibit",
        (),
        False,
        attrs={"visitors": []},
    )
    family = [
        visitor("Noa", 8),
        visitor("Amit", 11),
        visitor("Dana", 9),
        visitor("Gal", 40),
    ]
    expect_method_return(
        EXERCISE,
        "Exhibit",
        ("Maps", 6, 10),
        "is_family_exhibit",
        (),
        True,
        attrs={"visitors": family},
    )
    not_family = [
        visitor("Noa", 8),
        visitor("Dana", 30),
        visitor("Gal", 40),
    ]
    expect_method_return(
        EXERCISE,
        "Exhibit",
        ("Maps", 6, 10),
        "is_family_exhibit",
        (),
        False,
        attrs={"visitors": not_family},
    )
    expect_method_return(
        EXERCISE,
        "Exhibit",
        ("Maps", 6, 1),
        "add_visitor",
        (visitor("Amit", 11),),
        False,
        attrs={"visitors": [visitor("Noa", 8)]},
    )


def test_museum_methods():
    sold = bare_object(
        "Exhibit",
        {
            "title": "Maps",
            "min_age": 6,
            "capacity": 1,
            "visitors": [visitor("Noa", 20)],
        },
    )
    open_exhibit = bare_object(
        "Exhibit",
        {
            "title": "Clay",
            "min_age": 10,
            "capacity": 4,
            "visitors": [visitor("Amit", 12), visitor("Dana", 13)],
        },
    )
    family = bare_object(
        "Exhibit",
        {
            "title": "Boats",
            "min_age": 4,
            "capacity": 8,
            "visitors": [
                visitor("Noa", 8),
                visitor("Amit", 11),
                visitor("Dana", 9),
                visitor("Gal", 40),
            ],
        },
    )
    expect_method_print(
        EXERCISE,
        "Museum",
        ("Harbor",),
        "print_sold_out",
        (),
        "Maps\n",
        attrs={"exhibits": [sold, open_exhibit, family]},
    )
    expect_method_return(
        EXERCISE,
        "Museum",
        ("Harbor",),
        "family_exhibit_titles",
        (),
        ["Boats"],
        attrs={"exhibits": [sold, open_exhibit, family]},
    )
    expect_method_return(
        EXERCISE,
        "Museum",
        ("Harbor",),
        "family_exhibit_titles",
        (),
        [],
        attrs={"exhibits": [open_exhibit]},
    )
