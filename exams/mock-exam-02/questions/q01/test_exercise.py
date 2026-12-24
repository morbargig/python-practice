from pathlib import Path

from tests.exam_support import expect_exam_main, expect_exam_return

EXERCISE = Path(__file__).resolve().parent


def test_ready_tag_helper():
    expect_exam_return(EXERCISE, "is_ready_tag", ("A12",), True)
    expect_exam_return(EXERCISE, "is_ready_tag", ("plot4",), True)
    expect_exam_return(EXERCISE, "is_ready_tag", ("12A",), False)
    expect_exam_return(EXERCISE, "is_ready_tag", ("B7",), False)
    expect_exam_return(EXERCISE, "is_ready_tag", ("A 1",), False)
    expect_exam_return(EXERCISE, "is_ready_tag", ("",), False)
    expect_exam_return(EXERCISE, "is_ready_tag", ("a90",), True)
    expect_exam_return(EXERCISE, "is_ready_tag", ("Z-3",), True)
    expect_exam_return(EXERCISE, "is_ready_tag", ("Q",), False)
    expect_exam_return(EXERCISE, "is_ready_tag", ("m4x",), False)


def test_main_counts_ready_tags():
    expect_exam_main(EXERCISE, "A12\n12A\nplot4\nSTOP\n", "2\n")
    expect_exam_main(EXERCISE, "STOP\n", "0\n")
    expect_exam_main(EXERCISE, "a90\nB7\nZ-3\nA 1\nSTOP\n", "2\n")
