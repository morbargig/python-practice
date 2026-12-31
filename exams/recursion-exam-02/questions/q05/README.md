# Question 5. Count values with odd digits

Recursion Exam 02 · Automated

This is unofficial practice material. It is not an official Mahat examination.
It is a topic-specific recursion exam. It is not a complete 97103 paper.

| | |
| --- | --- |
| Question | 5 |
| Identifier | `recursion-exam-02-q05` |
| Difficulty | Intermediate |
| Points | 12 |
| Assessment | Automated |

Assume `values` is a list of integers. The list may be empty.

A number has **only odd digits** when it is greater than 0 and every digit is odd. Digit 0 is even. A negative number does not have only odd digits.

The functions from Question 1 are given again. Do not change them.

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

## Task — 12 points

Write `count_all_odd`. Keep this signature:

```python
def count_all_odd(values, index=0):
```

Return how many elements from `index` to the end have only odd digits. Use recursion. Do not use a loop in `count_all_odd`. You may call `all_odd_digits`. An empty list returns 0.


## Submit

Write `count_all_odd` in `exercise.py`. Keep the given names. Remove `raise NotImplementedError` when you write the function.

Print and return stay different. If the question asks for a returned value, return it.

## Test

From the repository root:

```bash
python -m pytest exams/recursion-exam-02/questions/q05
```

A passing test checks the public cases named in the test file. It does not prove that every restriction was followed.

The unfinished starter fails until you write the program.

---

Previous: [Question 4. Explain a digit count](../q04/README.md) · Next: End
