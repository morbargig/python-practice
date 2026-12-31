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


def test_session_constructor():
    expect_construct_attrs(
        EXERCISE,
        "Session",
        ("Dana", 45, "T"),
        {"artist": "Dana", "minutes": 45, "kind": "T"},
    )
    expect_construct_attrs(
        EXERCISE,
        "Session",
        ("Noam", 0, "M"),
        {"artist": "Noam", "minutes": 20, "kind": "M"},
    )
    expect_construct_attrs(
        EXERCISE,
        "Session",
        ("Gal", 50, "Z"),
        {"artist": "Gal", "minutes": 50, "kind": "R"},
    )
    expect_construct_attrs(
        EXERCISE,
        "Session",
        ("Tal", -10, "T"),
        {"artist": "Tal", "minutes": 20, "kind": "T"},
    )


def test_minutes_for_kind():
    sessions = [
        bare_object("Session", {"artist": "Dana", "minutes": 45, "kind": "T"}),
        bare_object("Session", {"artist": "Noam", "minutes": 30, "kind": "R"}),
        bare_object("Session", {"artist": "Gal", "minutes": 20, "kind": "T"}),
    ]
    expect_method_return(
        EXERCISE,
        "Studio",
        (4, "haifa"),
        "minutes_for_kind",
        ("T",),
        65,
        attrs={"sessions": sessions},
    )
    _expect_minutes("M", sessions, 0)
    _expect_minutes("R", [], 0)


def _expect_minutes(kind, sessions, expected):
    report = run_exam_command(
        EXERCISE,
        {
            "op": "method",
            "class": "Studio",
            "construct_args": [4, "haifa"],
            "attrs": {"sessions": sessions},
            "method": "minutes_for_kind",
            "args": [kind],
            "read_attrs": [],
        },
    )
    if report.get("status") == "not_finished":
        raise AssertionError("The exercise is not finished. Write the function named in the exercise.")
    if report.get("status") != "ok":
        raise AssertionError(report.get("error") or "minutes_for_kind did not return a value.")
    actual = unpack(report.get("result"))
    if actual != expected:
        raise ReturnedValueMismatch(
            "The returned value does not match.\n"
            f"Expected: {expected!r}\n"
            f"Got: {actual!r} ({type(actual).__name__})"
        )


def test_print_busiest_city():
    haifa = bare_object(
        "Studio",
        {
            "studio_id": 1,
            "city": "haifa",
            "sessions": [
                bare_object("Session", {"artist": "Dana", "minutes": 40, "kind": "T"}),
            ],
        },
    )
    eilat = bare_object(
        "Studio",
        {
            "studio_id": 2,
            "city": "eilat",
            "sessions": [
                bare_object("Session", {"artist": "Noam", "minutes": 25, "kind": "T"}),
                bare_object("Session", {"artist": "Gal", "minutes": 35, "kind": "T"}),
            ],
        },
    )
    acre = bare_object(
        "Studio",
        {
            "studio_id": 3,
            "city": "acre",
            "sessions": [
                bare_object("Session", {"artist": "Tal", "minutes": 50, "kind": "M"}),
            ],
        },
    )
    expect_exam_print(EXERCISE, "print_busiest_city", ([haifa, eilat, acre], "T"), "eilat\n")
    expect_exam_print(EXERCISE, "print_busiest_city", ([haifa, eilat, acre], "M"), "acre\n")
    expect_exam_print(EXERCISE, "print_busiest_city", ([], "T"), "NONE\n")
