# Question 5. Cold drops in a weather log

Mock Exam 03 · Section B · Automated

This is unofficial practice material. It is not an official Mahat examination.

| | |
| --- | --- |
| Question | 5 |
| Section | B |
| Points | 15 |
| Learning objectives | Traverse record-like values. Write a helper for one index. Create a new result list. |
| Prerequisites | Lists, functions, and comparisons |
| Assessment | Automated |

A weather log is a list of readings. Each reading is a list `[day, temperature]`.

A **cold drop** at index `k` happens only when `k` is greater than 0, the temperature at `k - 1` is greater than `limit`, and the temperature at `k` is less than or equal to `limit`.

Index `0` is never a cold drop. A previous temperature equal to `limit` is not greater than the limit. A current temperature equal to `limit` is a cold drop if the previous temperature is greater than the limit.

Example: `[[1, 12], [2, 7], [3, 9], [4, 6], [5, 8]]` with `limit = 8` has cold drops on days `2` and `4`.

## Part a — 5 points

Write `is_cold_drop`. Keep this signature:

```python
def is_cold_drop(log, k, limit):
```

Return `True` if index `k` is a cold drop. Otherwise return `False`. If `k` is outside the list, return `False`.

## Part b — 6 points

Write `cold_drop_days`. Keep this signature:

```python
def cold_drop_days(log, limit):
```

Return a new list of the day numbers of the cold drops, in order. Use `is_cold_drop`. Do not change the original log. If none match, return an empty list.

## Part c — 4 points

The log has `n` readings.

1. What is the shortest possible list returned by `cold_drop_days`? Give an example with `n = 4`.
2. What is the longest possible list returned by `cold_drop_days`? Give an example with `n = 4`.

Start the quiz for part c. Leave a value as `null` until you choose.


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
python -m pytest exams/mock-exam-03/questions/q05
```

The Hebrew page is [README.he.md](README.he.md).

## Quiz

### c1

What is the shortest possible list returned by cold_drop_days?

- `A`: 0
- `B`: 1
- `C`: n
- `D`: n - 1

Choose exactly one option.

### c2

Which example with n = 4 reaches that shortest length?

- `A`: [[1, 8], [2, 8], [3, 8], [4, 8]] with limit 8
- `B`: [[1, 12], [2, 7], [3, 9], [4, 6]] with limit 8
- `C`: [[1, 9], [2, 8], [3, 9], [4, 8]] with limit 8
- `D`: [[1, 10], [2, 1], [3, 10], [4, 1]] with limit 8

Choose exactly one option.

### c3

What is the longest possible list returned by cold_drop_days for n = 4?

- `A`: 4
- `B`: 3
- `C`: 2
- `D`: 1

Choose exactly one option.

### c4

Which example with n = 4 reaches that longest length?

- `A`: [[1, 9], [2, 8], [3, 9], [4, 8]] with limit 8
- `B`: [[1, 8], [2, 8], [3, 8], [4, 8]] with limit 8
- `C`: [[1, 1], [2, 2], [3, 3], [4, 4]] with limit 8
- `D`: [[1, 12], [2, 11], [3, 10], [4, 9]] with limit 8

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
python scripts/run_quiz.py exams/mock-exam-03/questions/q05
```

On some computers the command is `python3`.

Choose your answers in the window.

Your answers will be saved automatically in `answers.json`.

If a window cannot open, the same command uses the terminal.

Do not edit `answers.json` by hand.

## Check your answers

From the repository root:

```bash
python -m pytest exams/mock-exam-03/questions/q05
```

---

Previous: [Question 4. Library loan days](../q04/README.md) · Next: [Question 6. Studio recording sessions](../q06/README.md)
