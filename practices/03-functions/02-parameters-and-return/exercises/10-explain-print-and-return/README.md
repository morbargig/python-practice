# Explain Print and Return

| | |
| --- | --- |
| Exercise ID | `py.m03.param.w01` |
| Activity | Explain the algorithm |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Explain why print and return are different. |
| Prerequisites | py.m03.param.e05 |

## Task

Explain why this function can print `5` and still give back `None`.

```python
def add(left, right):
    print(left + right)
```

Then explain what changes if the function returns `left + right` and does not print.

Use this call: `result = add(2, 3)`.

Write the explanation in `answer.md`. Replace `Write your explanation here.` Pytest does not grade the words.

## Input

There is no program input.

Do not call `input()`.

## Output

Write the explanation under `Answer:` in `answer.md`.

## Examples

### Example 1

The call `add(2, 3)` in the printed version writes:

```text
5
```

The value stored in `result` is not `5`.

### Example 2

If `add` returns the sum and `main` prints `result`, the screen can still show `5`. The stored value is then the sum.

## Restrictions

- Use short sentences.
- Use the words print and return.
- Say what the caller receives.

## Edge cases

- A printed line can appear even when the returned value is `None`.
- A returned value can stay unused if the caller never prints it.

## Steps

1. Read the problem.
2. Identify the input.
3. Identify the expected output.
4. Design the algorithm.
5. Trace the algorithm by hand.
6. Write the explanation under Answer:.
7. Read the explanation again.
8. Check the edge cases named in the task.
9. Explain the solution in your own words.

## Hints

- Print writes a line.
- Return gives a value back to the caller.

## Where you write

Edit `answer.md`. Keep the line `Answer:`. Replace the placeholder sentence.

## Test

From the repository root:

```bash
python -m pytest practices/03-functions/02-parameters-and-return/exercises/10-explain-print-and-return
```

Pytest only checks that the placeholder is gone. Your instructor reads the words.

## Common mistakes

- The placeholder is still in `answer.md`.
- The explanation says print and return are the same step.

The subject page is [README.md](../../README.md).
