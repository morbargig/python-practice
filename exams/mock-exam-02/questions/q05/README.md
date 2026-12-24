# Question 5. Score recoveries in a match log

This is unofficial practice material. It is not an official Mahat examination.

| | |
| --- | --- |
| Question | 5 |
| Section | B |
| Points | 15 |
| Learning objectives | Traverse record-like values. Write a helper for one index. Create a new result list. |
| Prerequisites | Lists, functions, and comparisons |
| Assessment | Automated and manual |

A match log is a list of readings. Each reading is a list `[round, score]`.

A **recovery** at index `k` happens only when `k` is greater than 0, the score at `k - 1` is less than `floor`, and the score at `k` is greater than or equal to `floor`.

Index `0` is never a recovery. A previous score equal to `floor` is not below the floor. A current score equal to `floor` is a recovery if the previous score is below the floor.

Example: `[[1, 40], [2, 55], [3, 48], [4, 62], [5, 51]]` with `floor = 50` has recoveries in rounds `2` and `4`.

## Part a — 5 points

Write `is_recovery`. Keep this signature:

```python
def is_recovery(log, k, floor):
```

Return `True` if index `k` is a recovery. Otherwise return `False`. If `k` is outside the list, return `False`.

## Part b — 6 points

Write `recovery_rounds`. Keep this signature:

```python
def recovery_rounds(log, floor):
```

Return a new list of the round numbers where a recovery occurred, in order. Use `is_recovery`. Do not change the original log.

## Part c — 4 points

A log has `n` readings.

1. What is the smallest possible length of the list returned by `recovery_rounds`? Give a log of length 4 and a `floor` that reach that length.
2. What is the largest possible length of the list returned by `recovery_rounds`? Give a log of length 4 and a `floor` that reach that length.

Write part c in `answer.md`.

## Restrictions

- Keep the function names.
- Use `is_recovery` in `recovery_rounds`.
- Create a new list. Do not change the original log.
- Less than is not less than or equal to.
- Greater than or equal to includes equality.

## Edge cases

- A log with one reading returns an empty list.
- Index `0` is not a recovery.
- A previous score equal to `floor` is not a recovery.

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
python -m pytest exams/mock-exam-02/questions/q05
```

The Hebrew page is [README.he.md](README.he.md).
