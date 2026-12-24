# Question 5. Heat jumps in a weather log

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

A **heat jump** at index `k` happens only when `k` is greater than 0, and the temperature at `k` is greater than the temperature at `k - 1` by more than `limit`.

Index `0` is never a heat jump. A rise equal to `limit` is not a heat jump.

Example: `[[1, 20], [2, 21], [3, 26], [4, 25], [5, 30]]` with `limit = 3` has heat jumps on days `3` and `5`.

## Part a — 5 points

Write `is_heat_jump`. Keep this signature:

```python
def is_heat_jump(log, k, limit):
```

Return `True` if index `k` is a heat jump. Otherwise return `False`. If `k` is outside the log, return `False`.

## Part b — 6 points

Write `heat_jump_days`. Keep this signature:

```python
def heat_jump_days(log, limit):
```

Return a new list of the day numbers where a heat jump occurred, in order. Use `is_heat_jump`. Do not change the original log.

## Part c — 4 points

A log has `n` readings.

1. What is the smallest possible length of the list returned by `heat_jump_days`? Give a log of length 4 and a `limit` that reach that length.
2. What is the largest possible length of the list returned by `heat_jump_days`? Give a log of length 4 and a `limit` that reach that length.

Write part c in `answer.md`.

## Restrictions

- Keep the function names.
- Use `is_heat_jump` in `heat_jump_days`.
- Create a new list. Do not change the original log.
- Greater than is not greater than or equal to.

## Edge cases

- A log with one reading returns an empty list.
- Index `0` is not a heat jump.
- Equal temperatures are not a heat jump.
- A rise equal to `limit` is not a heat jump.
- An index outside the log is not a heat jump.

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
python -m pytest exams/mock-exam-01/questions/q05
```

The Hebrew page is [README.he.md](README.he.md).
