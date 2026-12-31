# Question 4. Explain a digit count

This is unofficial practice material. It is not an official Mahat examination.
It is a topic-specific recursion exam. It is not a complete 97103 paper.

| | |
| --- | --- |
| Question | 4 |
| Identifier | `recursion-exam-02-q04` |
| Difficulty | Intermediate |
| Points | 12 |
| Assessment | Manual |

Assume `n` is an integer greater than or equal to 0.

The function below is given. Do not change it.

```python
def count_big_digits(n):
    if n == 0:
        return 0
    add = 1 if n % 10 > 5 else 0
    return add + count_big_digits(n // 10)
```

Greater than does not include equality.

## Part a — 4 points

Write the returned value of `count_big_digits(17605)`.

## Part b — 4 points

Write the returned value of `count_big_digits(0)` and of `count_big_digits(9)`.

## Part c — 4 points

What does `count_big_digits(n)` do in general? Refer to the case `n == 0`.


## Submit

Write code in `exercise.py` when the question asks for a function. Keep the given names. Remove `raise NotImplementedError` when you write a function.

Write a trace or an explanation in `answer.md` when the question asks for one. Keep the line `Answer:`. Replace `Write your explanation here.`

Print and return stay different. If the question asks for a returned value, return it.

## Test

From the repository root:

```bash
python -m pytest exams/recursion-exam-02/questions/q04
```

A passing test checks that `answer.md` was started. It does not grade a written trace. The instructor grades written work.

The unfinished starter fails until you replace the placeholder in `answer.md`.
