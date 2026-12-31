# Explain a Digit Helper

| | |
| --- | --- |
| Exercise ID | `py.m14.rec.w06` |
| Activity | Explain the algorithm |
| Difficulty | Challenge |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Explain a wrapper and a recursive helper that carry a running total. |
| Prerequisites | py.m14.rec.w05 |

## Task

Read this function. Do not change it. The name does not tell you the purpose.

```python
def start(n):
    return helper(n, 0)


def helper(n, total):
    if n == 0:
        return total
    digit = n % 10
    if digit % 2 == 0:
        return helper(n // 10, total + digit)
    return helper(n // 10, total)
```

The domain is an integer `n` greater than or equal to 0.

Choose one purpose of `start`. Exactly one choice is correct.

1. It returns how many even digits `n` has.
2. It returns the sum of the even digits of `n`.
3. It returns the sum of all digits of `n`.
4. It returns `True` when every digit is even.

Then trace these calls:

- `start(246)`
- `start(135)`
- `start(0)`

Print four lines, in this form:

```text
choice NUMBER
first VALUE
second VALUE
zero VALUE
```

Then explain, in `answer.md`, the role of `total` and why `start` passes 0 as the first total.

Print and return stay different. A returned value is not printed unless you print it.

## Input

The program reads no input.

Do not call `input()`.

## Output

Print the four structured lines. Write the explanation in `answer.md`.

Write the explanation under `Answer:` in `answer.md`.

## Examples

### Example 1 — this exercise

Input:

The program reads no input.

Output:

Compute the structured lines by hand. This page does not show those lines.

### Example 2 — a different call

`start(8)` returns `8`. That call is not the structured answer.

## Restrictions

- Work by hand before you run the shown function.
- Keep the structured labels named on this page.
- Do not add a library.
- Do not use a dictionary, a set, or a tuple.

## Edge cases

- `start(0)` returns 0.
- An odd digit does not change `total`.
- `0` is an even digit, but `start(0)` uses the base case before it reads a digit.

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

- Follow `total` on each helper call.
- An even digit is added. An odd digit is skipped.

## Where you write

Edit `exercise.py`. Write the structured print lines inside `main()`. Leave the last lines that call `main()`.

Edit `answer.md`. Keep the line `Answer:`. Replace the placeholder sentence.

## Starter

The unfinished function raises `NotImplementedError`. The explanation still has the placeholder.

## Test

From the repository root:

```bash
python -m pytest practices/14-expert-algorithms/recursion/exercises/24-explain-a-digit-helper
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

Pytest checks the structured printed lines. Pytest only checks that the explanation placeholder is gone. Your instructor reads the words.

These public tests store the expected lines so they can check the result. A person who reads the test file can see those lines. They are not hidden.

## Common mistakes

- The even-digit count is printed instead of the even-digit sum.
- Odd digits are added to the total.
- The explanation placeholder is still in answer.md.

The subject page is [README.md](../../README.md).
