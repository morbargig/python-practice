# Question 3. Trace a ridge check

This is unofficial practice material. It is not an official Mahat examination.

| | |
| --- | --- |
| Question | 3 |
| Section | A |
| Points | 12 |
| Learning objectives | Trace an unfamiliar function. Identify its purpose. Explain an edge case. |
| Prerequisites | Lists, loops, and tracing |
| Assessment | Manual |

The function below is given. Do not change it.

```python
def is_ridge(values):
    n = len(values)
    if n < 3:
        return False
    peak = 0
    index = 1
    while index < n:
        if values[index] > values[peak]:
            peak = index
        index += 1
    if peak == 0 or peak == n - 1:
        return False
    index = 1
    while index <= peak:
        if values[index] <= values[index - 1]:
            return False
        index += 1
    while index < n:
        if values[index] >= values[index - 1]:
            return False
        index += 1
    return True
```

Greater than does not include equality. A peak at the first or last index is not allowed.

## Part a — 6 points

The list is `values = [2, 5, 8, 4, 1]`.

1. Trace `is_ridge(values)` with a trace table. Show `n`, `peak`, `index`, and the returned value.
2. Write the returned value.
3. Can a different order of the same numbers make `is_ridge` return a different value? Explain.

## Part b — 3 points

What does `is_ridge` do in general?

## Part c — 3 points

A student claims: if `is_ridge` returns `True`, then the list length is always odd.

Decide whether the claim is true. Explain. Use an example if you need one.

Write the answers in `answer.md`. Pytest only checks that the placeholder is gone. The instructor grades the words.


## Steps

1. Read the problem.
2. Identify the input.
3. Identify the expected output.
4. Design the algorithm.
5. Trace the algorithm by hand.
6. Write the code.
7. Test the result.
8. Check the edge cases.
9. Explain the solution.

## Test

From the repository root:

```bash
python -m pytest exams/mock-exam-03/questions/q03
```

The Hebrew page is [README.he.md](README.he.md).
