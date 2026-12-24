from pathlib import Path

from tests.exam_support import expect_exam_main, expect_exam_return

EXERCISE = Path(__file__).resolve().parent


def test_stable_label_helper():
    expect_exam_return(EXERCISE, "is_stable_label", ("A1A1",), True)
    expect_exam_return(EXERCISE, "is_stable_label", ("book",), True)
    expect_exam_return(EXERCISE, "is_stable_label", ("aaa",), False)
    expect_exam_return(EXERCISE, "is_stable_label", ("Aa",), True)
    expect_exam_return(EXERCISE, "is_stable_label", ("",), False)
    expect_exam_return(EXERCISE, "is_stable_label", ("Z",), True)
    expect_exam_return(EXERCISE, "is_stable_label", ("11211",), False)


def test_main_counts_stable_labels():
    expect_exam_main(EXERCISE, "book\naaa\nAa\nEND\n", "2\n")
    expect_exam_main(EXERCISE, "END\n", "0\n")
    expect_exam_main(EXERCISE, "Z\nZZ\nZZZ\nEND\n", "2\n")
