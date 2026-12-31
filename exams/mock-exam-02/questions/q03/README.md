# Question 3. Trace a wave check

Mock Exam 02 · Section A · Automated

This is unofficial practice material. It is not an official Mahat examination.

| | |
| --- | --- |
| Question | 3 |
| Section | A |
| Points | 12 |
| Learning objectives | Trace an unfamiliar function. Identify its purpose. Explain edge cases. |
| Prerequisites | Lists, loops, and tracing |
| Assessment | Automated |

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

Choose the quiz answers in `answers.json`. Pytest grades the choices.

## Restrictions

- Do not change `is_wave`.
- Keep the file name `answers.json`.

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

## Quiz

### a1

The list is values = [4, 7, 3, 8, 2, 6]. What does is_wave(values) return?

- `A`: True
- `B`: False
- `C`: 6
- `D`: None

Choose exactly one option.

### a2

At the start of that call, after the length check, what is up?

- `A`: True, because 7 > 4
- `B`: False, because 7 > 4
- `C`: True, because 4 > 7
- `D`: False, because the list length is 6

Choose exactly one option.

### a3

A different order of the same numbers can make is_wave return a different value.

- `T`: True
- `F`: False

Choose `T` or `F`.

### b

What does is_wave do in general?

- `A`: It returns True when the list has at least 3 values and neighboring comparisons strictly alternate up and down, starting from the first pair.
- `B`: It returns True when the list is sorted.
- `C`: It returns True when every value is greater than the previous value.
- `D`: It returns True when the first value is smaller than the last value.

Choose exactly one option.

### c

A student claims: if is_wave returns True, then the first value is always smaller than the last value. Which statement is correct?

- `A`: The claim is false. [6, 8, 2, 7, 3, 4] returns True, and 6 is not smaller than 4.
- `B`: The claim is true for every True result.
- `C`: The claim is false because is_wave never returns True.
- `D`: The claim is true only for lists of length 3.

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
python scripts/run_quiz.py exams/mock-exam-02/questions/q03
```

On some computers the command is `python3`.

Choose your answers in the window.

Your answers will be saved automatically in `answers.json`.

If a window cannot open, the same command uses the terminal.

Do not edit `answers.json` by hand.

## Check your answers

From the repository root:

```bash
python -m pytest exams/mock-exam-02/questions/q03
```

---

Previous: [Question 2. Positive numbers and rising pairs](../q02/README.md) · Next: [Question 4. Clinic visit minutes](../q04/README.md)
