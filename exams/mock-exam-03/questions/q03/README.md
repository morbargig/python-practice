# Question 3. Trace a ridge check

Mock Exam 03 · Section A · Automated

This is unofficial practice material. It is not an official Mahat examination.

| | |
| --- | --- |
| Question | 3 |
| Section | A |
| Points | 12 |
| Learning objectives | Trace an unfamiliar function. Identify its purpose. Explain an edge case. |
| Prerequisites | Lists, loops, and tracing |
| Assessment | Automated |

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

Choose the quiz answers in `answers.json`. Pytest grades the choices.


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

## Quiz

### a1

The list is values = [2, 5, 8, 4, 1]. What does is_ridge(values) return?

- `A`: True
- `B`: False
- `C`: 8
- `D`: None

Choose exactly one option.

### a2

In that call, which index is the peak?

- `A`: 0
- `B`: 1
- `C`: 2
- `D`: 4

Choose exactly one option.

### a3

A different order of the same numbers can make is_ridge return a different value.

- `T`: True
- `F`: False

Choose `T` or `F`.

### b

What does is_ridge do in general?

- `A`: It returns True when the list has at least 3 values, one peak that is not at an end, a strict increase up to that peak, and a strict decrease after it.
- `B`: It returns True when the list is sorted.
- `C`: It returns True when the list length is odd.
- `D`: It returns True when the largest value is first.

Choose exactly one option.

### c

A student claims: if is_ridge returns True, then the list length is always odd. Which statement is correct?

- `A`: The claim is false. [1, 3, 5, 2] returns True and has even length.
- `B`: The claim is true for every True result.
- `C`: The claim is false because is_ridge never returns True.
- `D`: The claim is true only when the peak is at index 0.

Choose exactly one option.

## How to answer the quiz

1. Read the supplied Python code.
2. Study each question.
3. Choose the correct answer.
4. Start the quiz and choose the answers in the window.
5. Run the test.
6. Review the feedback.
7. Retry when an answer is incorrect.

Leave a value as `null` until you choose. Use option ids such as `"A"` or `"T"`. A multiple-select answer is a list, such as `["A", "B"]`.

This is unofficial practice. The public tests store the expected choices so they can grade correctness. Those choices are not hidden.

## Start the quiz

From the repository root:

```bash
python scripts/run_quiz.py exams/mock-exam-03/questions/q03
```

On some computers the command is `python3`.

Choose your answers in the window.

Your answers will be saved automatically in `answers.json`.

If a window cannot open, the same command uses the terminal.

Do not edit `answers.json` by hand.

## Check your answers

From the repository root:

```bash
python -m pytest exams/mock-exam-03/questions/q03
```

---

Previous: [Question 2. Even digit sums](../q02/README.md) · Next: [Question 4. Library loan days](../q04/README.md)
