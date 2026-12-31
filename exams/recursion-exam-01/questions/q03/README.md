# Question 3. Count digits by recursion

Recursion Exam 01 · Automated

This is unofficial practice material. It is not an official Mahat examination.
It is a topic-specific recursion exam. It is not a complete 97103 paper.

| | |
| --- | --- |
| Question | 3 |
| Identifier | `recursion-exam-01-q03` |
| Difficulty | Easy |
| Points | 10 |
| Assessment | Automated |

Assume `n` is an integer greater than or equal to 0. The number 0 has one digit.

## Task — 10 points

Write `count_digits`. Keep this signature:

```python
def count_digits(n):
```

Return how many digits `n` has. Use recursion. Do not use a loop in `count_digits`. Do not convert `n` to a string.

Examples:

- `count_digits(0)` returns 1
- `count_digits(7)` returns 1
- `count_digits(40)` returns 2


## Submit

Write `count_digits` in `exercise.py`. Keep the given names. Remove `raise NotImplementedError` when you write the function.

Print and return stay different. If the question asks for a returned value, return it.

## Test

From the repository root:

```bash
python -m pytest exams/recursion-exam-01/questions/q03
```

A passing test checks the public cases named in the test file. It does not prove that every restriction was followed.

The unfinished starter fails until you write the program.

---

Previous: [Question 2. Trace a positive count](../q02/README.md) · Next: [Question 4. First even value](../q04/README.md)
