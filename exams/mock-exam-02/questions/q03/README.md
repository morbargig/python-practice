# Question 3. Trace a wave check

This is unofficial practice material. It is not an official Mahat examination.

| | |
| --- | --- |
| Question | 3 |
| Section | A |
| Points | 12 |
| Learning objectives | Trace an unfamiliar function. Identify its purpose. Explain edge cases. |
| Prerequisites | Lists, loops, and tracing |
| Assessment | Manual |

The function below is given. Do not change it.

```python
def is_wave(values):
    n = len(values)
    if n < 3:
        return False
    index = 1
    up = values[1] > values[0]
    while index < n:
        if up:
            if values[index] <= values[index - 1]:
                return False
        else:
            if values[index] >= values[index - 1]:
                return False
        up = not up
        index += 1
    return True
```

## Part a — 6 points

The list is `values = [4, 7, 3, 8, 2, 6]`.

1. Trace `is_wave(values)` with a trace table. Show `n`, `index`, `up`, and the returned value.
2. Write the returned value.
3. Can a different order of the same numbers make `is_wave` return a different value? Explain.

## Part b — 3 points

What does `is_wave` do in general?

## Part c — 3 points

A student claims: if `is_wave` returns `True`, then the first value is always smaller than the last value.

Decide whether the claim is true. Explain. Use an example if you need one.

## Input

A list of integers.

## Output

Write the answers in `answer.md`. Pytest only checks that the placeholder is gone. The instructor grades the words.

## Restrictions

- Do not change `is_wave`.
- Keep the line `Answer:` in `answer.md`.

## Edge cases

- A list shorter than 3.
- Two equal neighbors.
- A strictly increasing list.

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
python -m pytest exams/mock-exam-02/questions/q03
```

The Hebrew page is [README.he.md](README.he.md).
