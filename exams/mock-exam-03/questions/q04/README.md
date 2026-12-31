# Question 4. Library loan days

Mock Exam 03 · Section A · Automated

This is unofficial practice material. It is not an official Mahat examination.

| | |
| --- | --- |
| Question | 4 |
| Section | A |
| Points | 12 |
| Learning objectives | Read attributes of objects. Filter a list of objects. Add matching values. |
| Prerequisites | Classes, lists, and functions |
| Assessment | Automated |

The class `Loan` is given. Do not change it.

- `loan_id` — an integer
- `branch` — a string
- `days` — an integer
- `late` — an integer, the number of late days

## Part a — 6 points

Write `total_days`. Keep this signature:

```python
def total_days(loans, branch):
```

`loans` is a list of `Loan` objects. Return the sum of `days` for every loan whose branch is `branch`. If none match, return `0`.

## Part b — 6 points

Write `print_late_ids`. Keep this signature:

```python
def print_late_ids(loans, branch, min_late):
```

A loan is late enough for the branch when its branch is `branch` and `late` is greater than or equal to `min_late`. Print the `loan_id` of each matching loan, one id per line, in the original list order. If none match, print nothing.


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
python -m pytest exams/mock-exam-03/questions/q04
```

The Hebrew page is [README.he.md](README.he.md).

---

Previous: [Question 3. Trace a ridge check](../q03/README.md) · Next: [Question 5. Cold drops in a weather log](../q05/README.md)
