# Question 1. Wide-gap numbers

This is unofficial practice material. It is not an official Mahat examination.
It is a topic-specific recursion exam. It is not a complete 97103 paper.

| | |
| --- | --- |
| Question | 1 |
| Identifier | `recursion-exam-03-q01` |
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

## Part a — 8 points

Trace `is_wide_gap(135)`. Write each call of `gap_from`. Then write the returned value.

## Part b — 4 points

Write the returned value of `is_wide_gap(131)` and of `is_wide_gap(12)`.

## Part c — 8 points

What does `is_wide_gap(num)` do in general? Refer to a one-digit number and to a number with two or more digits.


## Submit

Write code in `exercise.py` when the question asks for a function. Keep the given names. Remove `raise NotImplementedError` when you write a function.

Write a trace or an explanation in `answer.md` when the question asks for one. Keep the line `Answer:`. Replace `Write your explanation here.`

Print and return stay different. If the question asks for a returned value, return it.

## Test

From the repository root:

```bash
python -m pytest exams/recursion-exam-03/questions/q01
```

A passing test checks that `answer.md` was started. It does not grade a written trace. The instructor grades written work.

The unfinished starter fails until you replace the placeholder in `answer.md`.
