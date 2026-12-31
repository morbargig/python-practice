# Question 5. Cold drops in a weather log

This is unofficial practice material. It is not an official Mahat examination.

| | |
| --- | --- |
| Question | 5 |
| Section | B |
| Points | 15 |
| Learning objectives | Traverse record-like values. Write a helper for one index. Create a new result list. |
| Prerequisites | Lists, functions, and comparisons |
| Assessment | Automated and manual |

A weather log is a list of readings. Each reading is a list `[day, temperature]`.

A **cold drop** at index `k` happens only when `k` is greater than 0, the temperature at `k - 1` is greater than `limit`, and the temperature at `k` is less than or equal to `limit`.

Index `0` is never a cold drop. A previous temperature equal to `limit` is not greater than the limit. A current temperature equal to `limit` is a cold drop if the previous temperature is greater than the limit.

Example: `[[1, 12], [2, 7], [3, 9], [4, 6], [5, 8]]` with `limit = 8` has cold drops on days `2` and `4`.

## Part a — 5 points

Write `is_cold_drop`. Keep this signature:

```python
def is_cold_drop(log, k, limit):
```

Return `True` if index `k` is a cold drop. Otherwise return `False`. If `k` is outside the list, return `False`.

## Part b — 6 points

Write `cold_drop_days`. Keep this signature:

```python
def cold_drop_days(log, limit):
```

Return a new list of the day numbers of the cold drops, in order. Use `is_cold_drop`. Do not change the original log. If none match, return an empty list.

## Part c — 4 points

The log has `n` readings.

1. What is the shortest possible list returned by `cold_drop_days`? Give an example with `n = 4`.
2. What is the longest possible list returned by `cold_drop_days`? Give an example with `n = 4`.

Write part c in `answer.md`.


## Steps

1. Read the problem.
2. Identify the input.
3. Identify the expected output.
4. Design the algorithm.
5. Trace the algorithm by hand.
6. Write the code.
7. Test the result.
8. Check the edge cases.
9. Explain the solution.

## Test

From the repository root:

```bash
python -m pytest exams/mock-exam-03/questions/q05
```

The Hebrew page is [README.he.md](README.he.md).
