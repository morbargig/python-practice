# Question 1. Trace odd digits with a helper

This is unofficial practice material. It is not an official Mahat examination.
It is a topic-specific recursion exam. It is not a complete 97103 paper.

| | |
| --- | --- |
| Question | 1 |
| Identifier | `recursion-exam-02-q01` |
| Difficulty | Intermediate |
| Points | 12 |
| Assessment | Manual |

Assume `n` is an integer. The functions below are given. Do not change them.

```python
def odd_digits_from(n):
    if n == 0:
        return True
    if (n % 10) % 2 == 0:
        return False
    return odd_digits_from(n // 10)


def all_odd_digits(n):
    if n < 0:
        return False
    if n == 0:
        return False
    return odd_digits_from(n)
```

An odd digit is 1, 3, 5, 7, or 9. Digit 0 is even.

## Part a — 6 points

Trace `all_odd_digits(135)`. Write each call of `odd_digits_from`. Then write the returned value.

## Part b — 3 points

Write the returned value of `all_odd_digits(125)`.

## Part c — 3 points

What does `all_odd_digits(n)` do in general? Refer to a negative number, to 0, and to a positive number.


## Submit

Write code in `exercise.py` when the question asks for a function. Keep the given names. Remove `raise NotImplementedError` when you write a function.

Write a trace or an explanation in `answer.md` when the question asks for one. Keep the line `Answer:`. Replace `Write your explanation here.`

Print and return stay different. If the question asks for a returned value, return it.

## Test

From the repository root:

```bash
python -m pytest exams/recursion-exam-02/questions/q01
```

A passing test checks that `answer.md` was started. It does not grade a written trace. The instructor grades written work.

The unfinished starter fails until you replace the placeholder in `answer.md`.
