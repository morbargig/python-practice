# Question 3. Reverse a range with two indexes

This is unofficial practice material. It is not an official Mahat examination.
It is a topic-specific recursion exam. It is not a complete 97103 paper.

| | |
| --- | --- |
| Question | 3 |
| Identifier | `recursion-exam-03-q03` |
| Difficulty | Advanced |
| Points | 20 |
| Assessment | Manual |

Assume `values` is a list of integers. `left` and `right` are indexes. Assume `0 <= left` and `right < len(values)`. The function may receive `left` greater than `right`.

The function below is given. Do not change it.

```python
def reverse_range(values, left, right):
    if left >= right:
        return
    values[left], values[right] = values[right], values[left]
    reverse_range(values, left + 1, right - 1)
```

This function changes the original list. It does not create a new list. It does not return a result value.

## Part a — 8 points

The list is `values = [4, 7, 1, 9, 2]`. Trace `reverse_range(values, 1, 3)`. Write the list after the call.

## Part b — 6 points

Write the list after `reverse_range(values, 0, 4)` if `values` starts as `[4, 7, 1, 9, 2]`.

## Part c — 6 points

What does `reverse_range` do in general? Explain the base case `left >= right`.


## Submit

Write code in `exercise.py` when the question asks for a function. Keep the given names. Remove `raise NotImplementedError` when you write a function.

Write a trace or an explanation in `answer.md` when the question asks for one. Keep the line `Answer:`. Replace `Write your explanation here.`

Print and return stay different. If the question asks for a returned value, return it.

## Test

From the repository root:

```bash
python -m pytest exams/recursion-exam-03/questions/q03
```

A passing test checks that `answer.md` was started. It does not grade a written trace. The instructor grades written work.

The unfinished starter fails until you replace the placeholder in `answer.md`.
