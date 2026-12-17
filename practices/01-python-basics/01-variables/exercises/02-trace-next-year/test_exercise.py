from pathlib import Path

from tests.support import expect_program, expect_student_region

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the printed line, then the names age and next_age in order"
HINT = "Use the names age and next_age. Print only next_age."
REVIEW = (
    "A variable is a name that keeps a value. "
    "Read the Variables page, then trace age and next_age by hand."
)


def test_trace_17():
    expect_program(
        EXERCISE,
        "",
        "18\n",
        steps=[("age", 17), ("next_age", 18)],
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_edit_region():
    expect_student_region(EXERCISE)
