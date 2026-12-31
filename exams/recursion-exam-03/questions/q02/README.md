# Question 2. Smallest wide-gap value

This is unofficial practice material. It is not an official Mahat examination.
It is a topic-specific recursion exam. It is not a complete 97103 paper.

| | |
| --- | --- |
| Question | 2 |
| Identifier | `recursion-exam-03-q02` |
| Difficulty | Advanced |
| Points | 20 |
| Assessment | Manual |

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

The list function below is also given. Do not change it.

```python
def smallest_wide(values, index=0):
    if index == len(values):
        return -1
    rest = smallest_wide(values, index + 1)
    current = values[index]
    if not is_wide_gap(current):
        return rest
    if rest == -1 or current < rest:
        return current
    return rest
```

Assume `values` is a list of positive integers. The list may be empty.

## Part a — 8 points

The list is `values = [12, 135, 8, 2468, 131]`. Trace `smallest_wide(values)`. You do not need to trace `is_wide_gap`. Write the returned value.

## Part b — 6 points

What does `smallest_wide` do in general? Include the empty list and a list with no wide-gap number.

## Part c — 6 points

Give a list of four positive integers for which `smallest_wide` returns `-1`. Explain why that list works.


## Submit

Write code in `exercise.py` when the question asks for a function. Keep the given names. Remove `raise NotImplementedError` when you write a function.

Write a trace or an explanation in `answer.md` when the question asks for one. Keep the line `Answer:`. Replace `Write your explanation here.`

Print and return stay different. If the question asks for a returned value, return it.

## Test

From the repository root:

```bash
python -m pytest exams/recursion-exam-03/questions/q02
```

A passing test checks that `answer.md` was started. It does not grade a written trace. The instructor grades written work.

The unfinished starter fails until you replace the placeholder in `answer.md`.
