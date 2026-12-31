# Explain a Number Function

| | |
| --- | --- |
| Exercise ID | `py.m14.rec.w01` |
| Activity | Explain the algorithm |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Identify what a numerical recursive function returns. |
| Prerequisites | py.m14.rec.t04 |

## Task

Read this function. Do not change it. The name does not tell you the purpose.

```python
def process(n):
    if n < 10:
        return 1
    return 1 + process(n // 10)
```

The domain is an integer `n` greater than or equal to 0.

Choose one purpose. Exactly one choice is correct.

1. It returns `n` itself.
2. It returns how many digits `n` has.
3. It returns the sum of the digits of `n`.
4. It returns `n // 10`.

Then trace `process(305)` and `process(0)`.

Print three lines, in this form:

```text
choice NUMBER
process 305 VALUE
process 0 VALUE
```

Then explain, in `answer.md`, what the returned value represents and why `process(0)` returns that value.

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

Trace `process(40)` by hand. That call is not the structured answer.

## Restrictions

- Work by hand before you run the shown function.
- Keep the structured labels named on this page.
- Do not add a library.
- Do not use a dictionary, a set, or a tuple.

## Edge cases

- `0` is less than 10.
- `305` is greater than or equal to 10.
- Read the base case before you trace `process(0)`.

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

- Read the base case. Then trace `process(305)` by hand.
- Compare the four choices with a call you trace yourself.

## Where you write

Edit `exercise.py`. Write the structured print lines inside `main()`. Leave the last lines that call `main()`.

Edit `answer.md`. Keep the line `Answer:`. Replace the placeholder sentence.

## Starter

The unfinished function raises `NotImplementedError`. The explanation still has the placeholder.

## Test

From the repository root:

```bash
python -m pytest practices/14-expert-algorithms/recursion/exercises/19-explain-a-number-function
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

Pytest checks the structured printed lines. Pytest only checks that the explanation placeholder is gone. Your instructor reads the words.

These public tests store the expected lines so they can check the result. A person who reads the test file can see those lines. They are not hidden.

## Common mistakes

- The choice number is missing.
- A traced value is missing.
- The explanation placeholder is still in answer.md.

The subject page is [README.md](../../README.md).
