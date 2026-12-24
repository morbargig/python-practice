# Question 3. Trace a valley check

This is unofficial practice material. It is not an official Mahat examination.

| | |
| --- | --- |
| Question | 3 |
| Section | A |
| Points | 12 |
| Learning objectives | Trace an unfamiliar function. Identify its purpose. Decide about an edge case. |
| Prerequisites | Lists, loops, and tracing |
| Assessment | Automated |

The function below is given. Do not change it.

```python
def is_valley(values):
    n = len(values)
    if n < 3:
        return False
    index = 0
    while index + 1 < n and values[index] > values[index + 1]:
        index += 1
    if index == 0 or index == n - 1:
        return False
    while index + 1 < n and values[index] < values[index + 1]:
        index += 1
    return index == n - 1
```

Choose one answer for each part. Each part has exactly one correct choice.

## Part a — 6 points

The list is `values = [9, 6, 3, 4, 8, 8]`.

What is true about `is_valley(values)`?

1. The function returns `True`, because the values first decrease and then increase.
2. The function returns `True`, because the smallest value is not at an end.
3. The function returns `False`, because the last two values are equal, so the increasing walk stops before the last index.
4. The function returns `False`, because the list never starts with a decrease.

## Part b — 3 points

What does `is_valley` do in general?

1. It returns `True` when the list has at least 3 values, strictly decreases to one bottom, and then strictly increases to the end.
2. It returns `True` when the smallest value is not the first value and not the last value.
3. It returns `True` when the list is sorted from the smallest value to the largest value.
4. It returns `True` when every pair of neighbors is different.

## Part c — 3 points

A student claims: if `is_valley` returns `True`, then every pair of neighbors is different.

Which statement is correct?

1. The claim is false. `[9, 6, 3, 4, 8, 8]` returns `True` and has two equal neighbors.
2. The claim is false. `[4, 3, 3, 5]` returns `True`.
3. The claim is false. A list of length 2 can return `True`.
4. The claim is true. A `True` result means the list strictly decreases and then strictly increases, so no two neighbors are equal.

## Input

A list of integers. You do not call the function in your answer file.

## Output

Write three integers in `quiz_answers.py`.

## How to answer

1. Open `quiz_answers.py`.
2. Keep the dictionary named `answers`.
3. Replace each `None` with an integer from 1 to 4.
4. Do not change `is_valley` in `exercise.py`.
5. Do not write a long explanation.

This demonstration is not Question 3. It only shows the answer format:

```python
answers = {
    "a": 2,
    "b": 4,
    "c": 1,
}
```

Each value must be an integer. `2` is valid. `"2"`, `2.0`, `True`, `0`, and `5` are not valid.

## Restrictions

- Do not change `is_valley`.
- Keep the file name `quiz_answers.py`.
- Keep the dictionary name `answers`.
- Use only the keys `"a"`, `"b"`, and `"c"`.

## Edge cases

- A list shorter than 3.
- Two equal neighbors.
- A strictly decreasing list.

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

For this quiz, write the three choices instead of a program. Then run the test.

## Test

From the repository root:

```bash
python -m pytest exams/mock-exam-01/questions/q03
```

`PASS` means all three choices are correct.

`FAIL` means a submitted choice is wrong, or a value is not an integer from 1 to 4.

`UNRESOLVED` means a choice is still `None`.

If a test fails, change the integer in `quiz_answers.py` and run the same command again. The failure names the part. It does not print the correct choice.

This is unofficial self-practice. The public tests must store the expected choices to check correctness. A person who reads `test_exercise.py` can see those choices. They are not hidden.

The Hebrew page is [README.he.md](README.he.md).
