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


def test_lesson_constructor():
    expect_construct_attrs(
        EXERCISE,
        "Lesson",
        ("Dana", 45, "A"),
        {"student": "Dana", "minutes": 45, "level": "A"},
    )
    expect_construct_attrs(
        EXERCISE,
        "Lesson",
        ("Noam", 0, "I"),
        {"student": "Noam", "minutes": 30, "level": "I"},
    )
    expect_construct_attrs(
        EXERCISE,
        "Lesson",
        ("Gal", 50, "Z"),
        {"student": "Gal", "minutes": 50, "level": "B"},
    )
    expect_construct_attrs(
        EXERCISE,
        "Lesson",
        ("Tal", -10, "A"),
        {"student": "Tal", "minutes": 30, "level": "A"},
    )


def test_minutes_for_level():
    lessons = [
        bare_object("Lesson", {"student": "Dana", "minutes": 45, "level": "A"}),
        bare_object("Lesson", {"student": "Noam", "minutes": 30, "level": "B"}),
        bare_object("Lesson", {"student": "Gal", "minutes": 20, "level": "A"}),
    ]
    expect_method_return(
        EXERCISE,
        "Course",
        (4, "west"),
        "minutes_for_level",
        ("A",),
        65,
        attrs={"lessons": lessons},
    )
    _expect_minutes("I", lessons, 0)
    _expect_minutes("B", [], 0)


def _expect_minutes(level, lessons, expected):
    report = run_exam_command(
        EXERCISE,
        {
            "op": "method",
            "class": "Course",
            "construct_args": [4, "west"],
            "attrs": {"lessons": lessons},
            "method": "minutes_for_level",
            "args": [level],
            "read_attrs": [],
        },
    )
    if report.get("status") == "not_finished":
        raise AssertionError("The exercise is not finished. Write the function named in the exercise.")
    if report.get("status") != "ok":
        raise AssertionError(report.get("error") or "minutes_for_level did not return a value.")
    actual = unpack(report.get("result"))
    if actual != expected:
        raise ReturnedValueMismatch(
            "The returned value does not match.\n"
            f"Expected: {expected!r}\n"
            f"Got: {actual!r} ({type(actual).__name__})"
        )


def test_print_busiest_campus():
    west = bare_object(
        "Course",
        {
            "course_id": 1,
            "campus": "west",
            "lessons": [
                bare_object("Lesson", {"student": "Dana", "minutes": 40, "level": "A"}),
            ],
        },
    )
    east = bare_object(
        "Course",
        {
            "course_id": 2,
            "campus": "east",
            "lessons": [
                bare_object("Lesson", {"student": "Noam", "minutes": 25, "level": "A"}),
                bare_object("Lesson", {"student": "Gal", "minutes": 35, "level": "A"}),
            ],
        },
    )
    south = bare_object(
        "Course",
        {
            "course_id": 3,
            "campus": "south",
            "lessons": [
                bare_object("Lesson", {"student": "Tal", "minutes": 50, "level": "B"}),
            ],
        },
    )
    expect_exam_print(EXERCISE, "print_busiest_campus", ([west, east, south], "A"), "east\n")
    expect_exam_print(EXERCISE, "print_busiest_campus", ([west, east, south], "B"), "south\n")
