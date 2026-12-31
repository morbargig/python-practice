# Question 6. Studio recording sessions

Mock Exam 03 · Section B · Automated

This is unofficial practice material. It is not an official Mahat examination.

| | |
| --- | --- |
| Question | 6 |
| Section | B |
| Points | 15 |
| Learning objectives | Write a constructor with validation. Aggregate values in a method. Find one studio. |
| Prerequisites | Classes, constructors, and lists |
| Assessment | Automated |

`Session` stores:

- `artist` — a string
- `minutes` — an integer
- `kind` — `'R'` rehearsal, `'T'` take, or `'M'` mix

`Studio` stores `studio_id`, `city`, and a list `sessions`. The `Studio` constructor is given.

## Part a — 3 points

Write the `Session` constructor. Keep this signature:

```python
def __init__(self, artist, minutes, kind):
```

- If `minutes` is not greater than 0, store `20`.
- If `kind` is not `'R'`, `'T'`, or `'M'`, store `'R'`.
- Store `artist` as given.

## Part b — 6 points

Write `minutes_for_kind` on `Studio`. Keep this signature:

```python
def minutes_for_kind(self, kind):
```

Return the sum of `minutes` for sessions of that kind. If none match, return `0`.

## Part c — 6 points

Write `print_busiest_city`. Keep this signature:

```python
def print_busiest_city(studios, kind):
```

Print the city of the studio with the largest total minutes for `kind`. If two studios tie, print the city of the first such studio in the list. If the list is empty, print `NONE`.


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
python -m pytest exams/mock-exam-03/questions/q06
```

The Hebrew page is [README.he.md](README.he.md).

---

Previous: [Question 5. Cold drops in a weather log](../q05/README.md) · Next: [Question 7. Trace a reverse pair score](../q07/README.md)
