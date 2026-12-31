# Question 6. Language course lessons

Mock Exam 02 · Section B · Automated

This is unofficial practice material. It is not an official Mahat examination.

| | |
| --- | --- |
| Question | 6 |
| Section | B |
| Points | 15 |
| Learning objectives | Write a constructor with validation. Aggregate values in a method. Find one campus. |
| Prerequisites | Classes, constructors, and lists |
| Assessment | Automated |

`Lesson` stores:

- `student` — a string
- `minutes` — an integer
- `level` — `'B'` beginner, `'I'` intermediate, or `'A'` advanced

`Course` stores `course_id`, `campus`, and a list `lessons`. The `Course` constructor is given.

## Part a — 3 points

Write the `Lesson` constructor. Keep this signature:

```python
def __init__(self, student, minutes, level):
```

- If `minutes` is not greater than 0, store `30`.
- If `level` is not `'B'`, `'I'`, or `'A'`, store `'B'`.
- Store `student` as given.

## Part b — 6 points

Write `minutes_for_level` on `Course`. Keep this signature:

```python
def minutes_for_level(self, level):
```

Return the total minutes of lessons whose `level` is `level`. If there are none, return `0`.

## Part c — 6 points

Write `print_busiest_campus`. Keep this signature:

```python
def print_busiest_campus(courses, level):
```

Print the campus of the course with the highest total minutes for `level`. Assume each campus appears at most once. Assume the list is not empty. Assume one course has a strictly highest total.

## Restrictions

- Keep the class names and the attribute names.
- Do not change the given `Course` constructor.

## Edge cases

- Minutes that are not greater than 0.
- An unknown level.
- A course with no lessons of that level.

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
python -m pytest exams/mock-exam-02/questions/q06
```

The Hebrew page is [README.he.md](README.he.md).

---

Previous: [Question 5. Score recoveries in a match log](../q05/README.md) · Next: [Question 7. Trace a shifted match score](../q07/README.md)
