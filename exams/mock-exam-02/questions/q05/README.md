# Question 5. Score recoveries in a match log

Mock Exam 02 · Section B · Automated

This is unofficial practice material. It is not an official Mahat examination.

| | |
| --- | --- |
| Question | 5 |
| Section | B |
| Points | 15 |
| Learning objectives | Traverse record-like values. Write a helper for one index. Create a new result list. |
| Prerequisites | Lists, functions, and comparisons |
| Assessment | Automated |

A match log is a list of readings. Each reading is a list `[round, score]`.

A **recovery** at index `k` happens only when `k` is greater than 0, the score at `k - 1` is less than `floor`, and the score at `k` is greater than or equal to `floor`.

Index `0` is never a recovery. A previous score equal to `floor` is not below the floor. A current score equal to `floor` is a recovery if the previous score is below the floor.

Example: `[[1, 40], [2, 55], [3, 48], [4, 62], [5, 51]]` with `floor = 50` has recoveries in rounds `2` and `4`.

## Part a — 5 points

Write `is_recovery`. Keep this signature:

```python
def is_recovery(log, k, floor):
```

Return `True` if index `k` is a recovery. Otherwise return `False`. If `k` is outside the list, return `False`.

## Part b — 6 points

Write `recovery_rounds`. Keep this signature:

```python
def recovery_rounds(log, floor):
```

Return a new list of the round numbers where a recovery occurred, in order. Use `is_recovery`. Do not change the original log.

## Part c — 4 points

A log has `n` readings.

1. What is the smallest possible length of the list returned by `recovery_rounds`? Give a log of length 4 and a `floor` that reach that length.
2. What is the largest possible length of the list returned by `recovery_rounds`? Give a log of length 4 and a `floor` that reach that length.

Start the quiz for part c. Leave a value as `null` until you choose.

## Restrictions

- Keep the function names.
- Use `is_recovery` in `recovery_rounds`.
- Create a new list. Do not change the original log.
- Less than is not less than or equal to.
- Greater than or equal to includes equality.

## Edge cases

- A log with one reading returns an empty list.
- Index `0` is not a recovery.
- A previous score equal to `floor` is not a recovery.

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
python -m pytest exams/mock-exam-02/questions/q05
```

The Hebrew page is [README.he.md](README.he.md).

## Quiz

### c1

What is the smallest possible length of the list returned by recovery_rounds?

- `A`: 0
- `B`: 1
- `C`: n
- `D`: n - 1

Choose exactly one option.

### c2

Which log of length 4 and floor reach that smallest length?

- `A`: [[1, 50], [2, 50], [3, 50], [4, 50]] with floor 50
- `B`: [[1, 40], [2, 50], [3, 40], [4, 50]] with floor 50
- `C`: [[1, 10], [2, 60], [3, 10], [4, 60]] with floor 50
- `D`: [[1, 49], [2, 50], [3, 51], [4, 52]] with floor 50

Choose exactly one option.

### c3

What is the largest possible length of the list returned by recovery_rounds for a log of length 4?

- `A`: 4
- `B`: 3
- `C`: 2
- `D`: 1

Choose exactly one option.

### c4

Which log of length 4 and floor reach that largest length?

- `A`: [[1, 40], [2, 50], [3, 40], [4, 50]] with floor 50
- `B`: [[1, 50], [2, 50], [3, 50], [4, 50]] with floor 50
- `C`: [[1, 60], [2, 70], [3, 80], [4, 90]] with floor 50
- `D`: [[1, 40], [2, 41], [3, 42], [4, 43]] with floor 50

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
python scripts/run_quiz.py exams/mock-exam-02/questions/q05
```

On some computers the command is `python3`.

Choose your answers in the window.

Your answers will be saved automatically in `answers.json`.

If a window cannot open, the same command uses the terminal.

Do not edit `answers.json` by hand.

## Check your answers

From the repository root:

```bash
python -m pytest exams/mock-exam-02/questions/q05
```

---

Previous: [Question 4. Clinic visit minutes](../q04/README.md) · Next: [Question 6. Language course lessons](../q06/README.md)
