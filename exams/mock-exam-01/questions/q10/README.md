# Question 10. Falling numbers by recursion

This is unofficial practice material. It is not an official Mahat examination.

| | |
| --- | --- |
| Question | 10 |
| Section | C |
| Points | 17 |
| Learning objectives | Trace recursive number analysis. Trace recursive list processing. Write a recursive function. |
| Prerequisites | Recursion, integer division, and lists |
| Assessment | Manual and automated |

A positive integer is a **falling number** when it has at least two digits and each digit is strictly greater than the digit to its right.

The functions below are given. Do not change them.

```python
def digit_gap(num, prev):
    if num == 0:
        return True
    last = num % 10
    if last <= prev:
        return False
    return digit_gap(num // 10, last)


def is_falling(num):
    if num < 10:
        return False
    return digit_gap(num // 10, num % 10)


def first_falling(values, index=0):
    if index == len(values):
        return -1
    if is_falling(values[index]):
        return values[index]
    return first_falling(values, index + 1)
```

## Part a — 6 points

1. Trace `is_falling(9521)` and write the returned value.
2. Write the returned value of `is_falling(9551)`.
3. What does `is_falling(num)` do in general? Refer to the different cases of `num`.

## Part b — 6 points

The list is `values = [12, 41, 21, 9]`.

1. Trace `first_falling(values)` and write the returned value. You do not need to trace `is_falling`.
2. What does `first_falling` do in general?

## Part c — 5 points

Write `all_falling`. Keep this signature:

```python
def all_falling(values):
```

Return `True` if every number in `values` is a falling number. Otherwise return `False`. An empty list returns `True`. Use recursion. Do not use a loop in `all_falling`. You may write two functions that work together. You may call `is_falling`.

Write parts a and b in `answer.md`.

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
python -m pytest exams/mock-exam-01/questions/q10
```

The Hebrew page is [README.he.md](README.he.md).
