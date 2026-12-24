from pathlib import Path

from tests.exam_support import expect_exam_return

EXERCISE = Path(__file__).resolve().parent


def test_edge_sum():
    expect_exam_return(EXERCISE, "edge_sum", (452,), 6)
    expect_exam_return(EXERCISE, "edge_sum", (19,), 10)
    expect_exam_return(EXERCISE, "edge_sum", (9,), 18)
    expect_exam_return(EXERCISE, "edge_sum", (10,), 1)
    expect_exam_return(EXERCISE, "edge_sum", (100,), 1)


def test_count_matching_pairs():
    expect_exam_return(EXERCISE, "count_matching_pairs", ([15, 24, 33, 8, 17],), 2)
    expect_exam_return(EXERCISE, "count_matching_pairs", ([9],), 0)
    expect_exam_return(EXERCISE, "count_matching_pairs", ([],), 0)
    expect_exam_return(EXERCISE, "count_matching_pairs", ([12, 21],), 1)
    expect_exam_return(EXERCISE, "count_matching_pairs", ([11, 22, 34],), 0)
