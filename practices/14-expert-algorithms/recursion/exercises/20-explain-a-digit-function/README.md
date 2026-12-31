# Explain a Digit Function

| | |
| --- | --- |
| Exercise ID | `py.m14.rec.w02` |
| Activity | Explain the algorithm |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Identify what a recursive digit function returns. |
| Prerequisites | py.m14.rec.w01 |

## Task

Read this function. Do not change it. The name does not tell you the purpose.

```python
def check(n):
    if n < 10:
        return n
    last = n % 10
    rest = check(n // 10)
    if last > rest:
        return last
    return rest
```

The domain is an integer `n` greater than or equal to 0.

Choose one purpose. Exactly one choice is correct.

1. It returns the last digit of `n`.
2. It returns the first digit of `n`.
3. It returns the largest digit of `n`.
4. It returns how many digits of `n` are greater than 0.

Then trace `check(274)` and `check(90)`.

Print three lines, in this form:

```text
choice NUMBER
check 274 VALUE
check 90 VALUE
```

Then explain, in `answer.md`, the role of `last` and the role of `rest`.

Print and return stay different. A returned value is not printed unless you print it.

## Input

The program reads no input.

Do not call `input()`.

## Output

Print the three structured lines. Write the explanation in `answer.md`.

Write the explanation under `Answer:` in `answer.md`.

## Examples

### Example 1 — this exercise

Input:

The program reads no input.

Output:

Compute the structured lines by hand. This page does not show those lines.

### Example 2 — a different call

Trace `check(41)` by hand. That call is not the structured answer.

## Restrictions

- Work by hand before you run the shown function.
- Keep the structured labels named on this page.
- Do not add a library.
- Do not use a dictionary, a set, or a tuple.

## Edge cases

- A one-digit number uses the base case.
- Read what `90 % 10` and `90 // 10` produce.
- Greater than does not include equal.

## Steps

1. Read the problem.
2. Identify the input.
3. Identify the expected output.
4. Design the algorithm. An algorithm is the steps that turn the input into the output.
5. Trace the algorithm by hand.
6. Write the code.
7. Test the result.
8. Check the edge cases.
9. Explain the solution in your own words.

## Hints

- Read what `last` and `rest` store.
- Trace `check(274)` by hand.

## Where you write

Edit `exercise.py`. Write the structured print lines inside `main()`. Leave the last lines that call `main()`.

Edit `answer.md`. Keep the line `Answer:`. Replace the placeholder sentence.

## Starter

The unfinished function raises `NotImplementedError`. The explanation still has the placeholder.

## Test

From the repository root:

```bash
python -m pytest practices/14-expert-algorithms/recursion/exercises/20-explain-a-digit-function
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

Pytest checks the structured printed lines. Pytest only checks that the explanation placeholder is gone. Your instructor reads the words.

These public tests store the expected lines so they can check the result. A person who reads the test file can see those lines. They are not hidden.

## Common mistakes

- The choice number is missing.
- A traced value is missing.
- The explanation placeholder is still in answer.md.

The subject page is [README.md](../../README.md).
