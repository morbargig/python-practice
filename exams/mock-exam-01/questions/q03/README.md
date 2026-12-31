# Question 3. Trace a valley check

Mock Exam 01 · Section A · Automated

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

- `A`: The function returns `True`, because the values first decrease and then increase.
- `B`: The function returns `True`, because the smallest value is not at an end.
- `C`: The function returns `False`, because the last two values are equal, so the increasing walk stops before the last index.
- `D`: The function returns `False`, because the list never starts with a decrease.

## Part b — 3 points

What does `is_valley` do in general?

- `A`: It returns `True` when the list has at least 3 values, strictly decreases to one bottom, and then strictly increases to the end.
- `B`: It returns `True` when the smallest value is not the first value and not the last value.
- `C`: It returns `True` when the list is sorted from the smallest value to the largest value.
- `D`: It returns `True` when every pair of neighbors is different.

## Part c — 3 points

A student claims: if `is_valley` returns `True`, then every pair of neighbors is different.

Which statement is correct?

- `A`: The claim is false. `[9, 6, 3, 4, 8, 8]` returns `True` and has two equal neighbors.
- `B`: The claim is false. `[4, 3, 3, 5]` returns `True`.
- `C`: The claim is false. A list of length 2 can return `True`.
- `D`: The claim is true. A `True` result means the list strictly decreases and then strictly increases, so no two neighbors are equal.

## Input

A list of integers. You do not call the function in your answer file.

## Output

Write the choices in `answers.json`.

## How to answer

1. Read the supplied Python code.
2. Study each question.
3. Choose the correct answer.
4. Start the quiz and choose the answers in the window.
5. Run the test.
6. Review the feedback.
7. Retry when an answer is incorrect.

Leave a value as `null` until you choose. Use option ids such as `"A"`.

This demonstration is not Question 3. It only shows the answer format:

```json
{
  "a": "B",
  "b": "D",
  "c": "A"
}
```

## Start the quiz

From the repository root:

```bash
python scripts/run_quiz.py exams/mock-exam-01/questions/q03
```

On some computers the command is `python3`.

Choose your answers in the window.

Your answers will be saved automatically in `answers.json`.

If a window cannot open, the same command uses the terminal.

Do not edit `answers.json` by hand.

## Check your answers

From the repository root:

```bash
python -m pytest exams/mock-exam-01/questions/q03
```

## Restrictions

- Do not change `is_valley`.
- Keep the file name `answers.json`.
- Use only the keys `"a"`, `"b"`, and `"c"`.

## Edge cases

- A list shorter than 3.
- Two equal neighbors.
- A strictly decreasing list.

## Steps

1. Read the problem.
2. Identify the input.
3. Identify the output.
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

`FAIL` means a submitted choice is wrong, or a value is not a valid option id.

`UNRESOLVED` means a choice is still `null`.

If a test fails, open the quiz again, change the choice, and run the same command again. The failure names the part. It does not print the correct choice.

This is unofficial self-practice. The public tests must store the expected choices to check correctness. A person who reads `test_exercise.py` can see those choices. They are not hidden.

The Hebrew page is [README.he.md](README.he.md).

---

Previous: [Question 2. Even numbers and adjacent pairs](../q02/README.md) · Next: [Question 4. Workshop seats](../q04/README.md)
