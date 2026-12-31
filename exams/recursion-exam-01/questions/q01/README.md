# Question 1. Trace a digit product

This is unofficial practice material. It is not an official Mahat examination.
It is a topic-specific recursion exam. It is not a complete 97103 paper.

| | |
| --- | --- |
| Question | 1 |
| Identifier | `recursion-exam-01-q01` |
| Difficulty | Beginner |
| Points | 10 |
| Assessment | Manual |

Assume `n` is an integer greater than or equal to 0.

The function below is given. Do not change it.

```python
def digit_product(n):
    if n < 10:
        return n
    return (n % 10) * digit_product(n // 10)
```

## Part a — 6 points

Trace `digit_product(234)`. Write each call and the value returned by that call. Then write the returned value of `digit_product(234)`.

Use this table:

| Call | `n` | Base case? | Returned value |
| --- | --- | --- | --- |
|  |  |  |  |

## Part b — 4 points

Write the returned value of `digit_product(105)`.


## Submit

Write code in `exercise.py` when the question asks for a function. Keep the given names. Remove `raise NotImplementedError` when you write a function.

Write a trace or an explanation in `answer.md` when the question asks for one. Keep the line `Answer:`. Replace `Write your explanation here.`

Print and return stay different. If the question asks for a returned value, return it.

## Test

From the repository root:

```bash
python -m pytest exams/recursion-exam-01/questions/q01
```

A passing test checks that `answer.md` was started. It does not grade a written trace. The instructor grades written work.

The unfinished starter fails until you replace the placeholder in `answer.md`.
