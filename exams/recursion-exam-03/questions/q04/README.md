# Question 4. Write a recursive all-values check

Recursion Exam 03 · Automated

This is unofficial practice material. It is not an official Mahat examination.
It is a topic-specific recursion exam. It is not a complete 97103 paper.

| | |
| --- | --- |
| Question | 4 |
| Identifier | `recursion-exam-03-q04` |
| Difficulty | Advanced |
| Points | 20 |
| Assessment | Automated |

A positive integer is a **wide-gap number** when it has at least two digits and every pair of neighboring digits differs by 2 or more.

Examples: `13` is a wide-gap number. `135` is a wide-gap number. `12` is not a wide-gap number, because 1 and 2 differ by 1. A one-digit number is not a wide-gap number.

The functions below are given. Do not change them.

```python
def gap_from(n, prev):
    if n == 0:
        return True
    last = n % 10
    gap = last - prev
    if gap < 0:
        gap = -gap
    if gap < 2:
        return False
    return gap_from(n // 10, last)


def is_wide_gap(num):
    if num < 10:
        return False
    return gap_from(num // 10, num % 10)
```

## Task — 20 points

Write `all_wide_gap`. Keep this signature:

```python
def all_wide_gap(values, index=0):
```

Return `True` if every number from `index` to the end is a wide-gap number. Otherwise return `False`. An empty list returns `True`. Use recursion. Do not use a loop in `all_wide_gap`. You may call `is_wide_gap`. You may write two functions that work together.

Assume `values` is a list of positive integers.


## Submit

Write `all_wide_gap` in `exercise.py`. Keep the given names. Remove `raise NotImplementedError` when you write the function.

Print and return stay different. If the question asks for a returned value, return it.

## Test

From the repository root:

```bash
python -m pytest exams/recursion-exam-03/questions/q04
```

A passing test checks the public cases named in the test file. It does not prove that every restriction was followed.

The unfinished starter fails until you write the program.

---

Previous: [Question 3. Reverse a range with two indexes](../q03/README.md) · Next: End
