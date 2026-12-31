# Question 3. Stop at the first non-positive value

This is unofficial practice material. It is not an official Mahat examination.
It is a topic-specific recursion exam. It is not a complete 97103 paper.

| | |
| --- | --- |
| Question | 3 |
| Identifier | `recursion-exam-02-q03` |
| Difficulty | Intermediate |
| Points | 12 |
| Assessment | Manual |

Assume `values` is a list of integers. The list may be empty. A positive number is greater than 0.

The function below is given. Do not change it.

```python
def all_positive(values, index=0):
    if index == len(values):
        return True
    if values[index] <= 0:
        return False
    return all_positive(values, index + 1)
```

## Part a — 6 points

Write the returned value of `all_positive([2, 5, 1])` and of `all_positive([2, 0, 1])`. You do not need a full table for the second call, but name the call that stops the walk.

## Part b — 6 points

Explain the two base cases. Why can the function return `False` before it reaches the end of the list?


## Submit

Write code in `exercise.py` when the question asks for a function. Keep the given names. Remove `raise NotImplementedError` when you write a function.

Write a trace or an explanation in `answer.md` when the question asks for one. Keep the line `Answer:`. Replace `Write your explanation here.`

Print and return stay different. If the question asks for a returned value, return it.

## Test

From the repository root:

```bash
python -m pytest exams/recursion-exam-02/questions/q03
```

A passing test checks that `answer.md` was started. It does not grade a written trace. The instructor grades written work.

The unfinished starter fails until you replace the placeholder in `answer.md`.
