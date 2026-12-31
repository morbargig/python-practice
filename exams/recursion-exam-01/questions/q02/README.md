# Question 2. Trace a positive count

This is unofficial practice material. It is not an official Mahat examination.
It is a topic-specific recursion exam. It is not a complete 97103 paper.

| | |
| --- | --- |
| Question | 2 |
| Identifier | `recursion-exam-01-q02` |
| Difficulty | Beginner |
| Points | 10 |
| Assessment | Manual |

Assume `values` is a list of integers. The list may be empty. `index` is a valid start index, or `len(values)`.

The function below is given. Do not change it.

```python
def count_positive_from(values, index):
    if index == len(values):
        return 0
    if values[index] > 0:
        return 1 + count_positive_from(values, index + 1)
    return count_positive_from(values, index + 1)
```

Greater than does not include equality. Zero is not greater than 0.

## Part a — 6 points

The list is `values = [3, -1, 0, 4]`.

Trace `count_positive_from(values, 0)`. Write each call. Then write the returned value.

## Part b — 4 points

Write the returned value of `count_positive_from(values, 2)` for the same list.


## Submit

Write code in `exercise.py` when the question asks for a function. Keep the given names. Remove `raise NotImplementedError` when you write a function.

Write a trace or an explanation in `answer.md` when the question asks for one. Keep the line `Answer:`. Replace `Write your explanation here.`

Print and return stay different. If the question asks for a returned value, return it.

## Test

From the repository root:

```bash
python -m pytest exams/recursion-exam-01/questions/q02
```

A passing test checks that `answer.md` was started. It does not grade a written trace. The instructor grades written work.

The unfinished starter fails until you replace the placeholder in `answer.md`.
