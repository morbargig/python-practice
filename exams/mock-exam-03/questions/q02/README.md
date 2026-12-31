# Question 2. Even digit sums

Mock Exam 03 · Section A · Automated

This is unofficial practice material. It is not an official Mahat examination.

| | |
| --- | --- |
| Question | 2 |
| Section | A |
| Points | 12 |
| Learning objectives | Add the digits of a non-negative integer. Count matching values. Add matching values. |
| Prerequisites | Remainder, lists, loops, and functions |
| Assessment | Automated |

A **digit-even** number is an integer greater than or equal to 0 whose digits add to an even number.

Examples:

- `24` is digit-even, because `2 + 4 = 6`.
- `13` is digit-even, because `1 + 3 = 4`.
- `12` is not digit-even, because `1 + 2 = 3`.
- `0` is digit-even, because its digit sum is 0.

A negative number is not digit-even.

## Part a — 6 points

Write `count_digit_even`. Keep this signature:

```python
def count_digit_even(numbers):
```

`numbers` is a list of integers. Return how many values are digit-even. Do not change the original list.

## Part b — 6 points

Write `sum_digit_even`. Keep this signature:

```python
def sum_digit_even(numbers):
```

Return the sum of the digit-even values. If none match, return `0`. Do not change the original list.

Do not convert a number to a string.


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
python -m pytest exams/mock-exam-03/questions/q02
```

The Hebrew page is [README.he.md](README.he.md).

---

Previous: [Question 1. Open parcel codes](../q01/README.md) · Next: [Question 3. Trace a ridge check](../q03/README.md)
