# Question 4. Clinic visit minutes

Mock Exam 02 · Section A · Automated

This is unofficial practice material. It is not an official Mahat examination.

| | |
| --- | --- |
| Question | 4 |
| Section | A |
| Points | 12 |
| Learning objectives | Read attributes of objects. Filter a list of objects. Add matching values. |
| Prerequisites | Classes, lists, and functions |
| Assessment | Automated |

The class `Visit` is given. Do not change it.

- `visit_id` — an integer
- `clinic` — a string
- `minutes` — an integer
- `priority` — an integer

## Part a — 6 points

Write `total_minutes`. Keep this signature:

```python
def total_minutes(visits, clinic):
```

`visits` is a list of `Visit` objects. Return the sum of `minutes` for every visit whose clinic is `clinic`. If none match, return `0`.

## Part b — 6 points

Write `print_urgent_ids`. Keep this signature:

```python
def print_urgent_ids(visits, clinic, min_priority):
```

A visit is urgent for the clinic when its clinic is `clinic` and `priority` is greater than or equal to `min_priority`. Print the `visit_id` of each urgent visit, one id per line, in the original list order. If none are urgent, print nothing.

## Input

A list of visits, a clinic, and a minimum priority.

## Output

`total_minutes` returns an integer.

`print_urgent_ids` prints integers.

## Restrictions

- Do not change the `Visit` class.
- Keep the function names.
- Keep the original list order when printing.
- Greater than or equal to includes equality.

## Edge cases

- No visit has the requested clinic.
- A priority equal to `min_priority` is urgent.
- An empty list returns 0 and prints nothing.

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
python -m pytest exams/mock-exam-02/questions/q04
```

The Hebrew page is [README.he.md](README.he.md).

---

Previous: [Question 3. Trace a wave check](../q03/README.md) · Next: [Question 5. Score recoveries in a match log](../q05/README.md)
