# Question 5. Heat jumps in a weather log

Mock Exam 01 · Section B · Automated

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

A **heat jump** at index `k` happens only when `k` is greater than 0, and the temperature at `k` is greater than the temperature at `k - 1` by more than `limit`.

Index `0` is never a heat jump. A rise equal to `limit` is not a heat jump.

Example: `[[1, 20], [2, 21], [3, 26], [4, 25], [5, 30]]` with `limit = 3` has heat jumps on days `3` and `5`.

## Part a — 5 points

Write `is_heat_jump`. Keep this signature:

```python
def is_heat_jump(log, k, limit):
```

Return `True` if index `k` is a heat jump. Otherwise return `False`. If `k` is outside the log, return `False`.

## Part b — 6 points

Write `heat_jump_days`. Keep this signature:

```python
def heat_jump_days(log, limit):
```

Return a new list of the day numbers where a heat jump occurred, in order. Use `is_heat_jump`. Do not change the original log.

## Part c — 4 points

A log has `n` readings.

1. What is the smallest possible length of the list returned by `heat_jump_days`? Give a log of length 4 and a `limit` that reach that length.
2. What is the largest possible length of the list returned by `heat_jump_days`? Give a log of length 4 and a `limit` that reach that length.

Start the quiz for part c. Leave a value as `null` until you choose.

## Restrictions

- Keep the function names.
- Use `is_heat_jump` in `heat_jump_days`.
- Create a new list. Do not change the original log.
- Greater than is not greater than or equal to.

## Edge cases

- A log with one reading returns an empty list.
- Index `0` is not a heat jump.
- Equal temperatures are not a heat jump.
- A rise equal to `limit` is not a heat jump.
- An index outside the log is not a heat jump.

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
python -m pytest exams/mock-exam-01/questions/q05
```

The Hebrew page is [README.he.md](README.he.md).

## Quiz

### c1

A log has n readings. What is the smallest possible length of the list returned by heat_jump_days?

- `A`: 0
- `B`: 1
- `C`: n
- `D`: n - 1

Choose exactly one option.

### c2

Which log of length 4 and limit reach that smallest length?

- `A`: [[1, 10], [2, 10], [3, 10], [4, 10]] with limit 3
- `B`: [[1, 10], [2, 20], [3, 30], [4, 40]] with limit 3
- `C`: [[1, 20], [2, 21], [3, 26], [4, 30]] with limit 3
- `D`: [[1, 1], [2, 5], [3, 9], [4, 13]] with limit 3

Choose exactly one option.

### c3

What is the largest possible length of the list returned by heat_jump_days for a log of length 4?

- `A`: 4
- `B`: 3
- `C`: 2
- `D`: 1

Choose exactly one option.

### c4

Which log of length 4 and limit reach that largest length?

- `A`: [[1, 1], [2, 5], [3, 9], [4, 13]] with limit 3
- `B`: [[1, 10], [2, 10], [3, 10], [4, 10]] with limit 3
- `C`: [[1, 20], [2, 21], [3, 22], [4, 23]] with limit 3
- `D`: [[1, 4], [2, 3], [3, 2], [4, 1]] with limit 0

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
python scripts/run_quiz.py exams/mock-exam-01/questions/q05
```

On some computers the command is `python3`.

Choose your answers in the window.

Your answers will be saved automatically in `answers.json`.

If a window cannot open, the same command uses the terminal.

Do not edit `answers.json` by hand.

## Check your answers

From the repository root:

```bash
python -m pytest exams/mock-exam-01/questions/q05
```

---

Previous: [Question 4. Workshop seats](../q04/README.md) · Next: [Question 6. Bike rental stations](../q06/README.md)
