# Question 2. Search a list by recursion

This is unofficial practice material. It is not an official Mahat examination.
It is a topic-specific recursion exam. It is not a complete 97103 paper.

| | |
| --- | --- |
| Question | 2 |
| Identifier | `recursion-exam-02-q02` |
| Difficulty | Intermediate |
| Points | 12 |
| Assessment | Manual |

Assume `values` is a list of integers. The list may be empty. `limit` is an integer.

The function below is given. Do not change it.

```python
def first_above(values, limit, index=0):
    if index == len(values):
        return -1
    if values[index] > limit:
        return values[index]
    return first_above(values, limit, index + 1)
```

Greater than does not include equality.

## Part a — 6 points

The list is `values = [2, 9, 4, 11]`. Trace `first_above(values, 8)`. Write the returned value.

## Part b — 6 points

What does `first_above` do in general? Include the empty list and the case where no element is greater than `limit`.


## Submit

Write code in `exercise.py` when the question asks for a function. Keep the given names. Remove `raise NotImplementedError` when you write a function.

Write a trace or an explanation in `answer.md` when the question asks for one. Keep the line `Answer:`. Replace `Write your explanation here.`

Print and return stay different. If the question asks for a returned value, return it.

## Test

From the repository root:

```bash
python -m pytest exams/recursion-exam-02/questions/q02
```

A passing test checks that `answer.md` was started. It does not grade a written trace. The instructor grades written work.

The unfinished starter fails until you replace the placeholder in `answer.md`.
