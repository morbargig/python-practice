# Predict a Different Stopping Sum

Functions · Predict the output · Easy

| | |
| --- | --- |
| Subject | Recursion |
| Exercise ID | `py.m14.rec.p04` |
| Activity | Predict the output |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Predict a returned sum when the base case is `n < 2`. |
| Prerequisites | py.m14.rec.p03 |

## Task

Read this program. Do not copy it into `exercise.py`.

```python
def add_down(n):
    if n < 2:
        return n
    return n + add_down(n - 2)


print(add_down(7))
```

Predict the returned value of `add_down(7)`. Then predict the printed line. Print only that line.

Print and return stay different. If the program prints a returned value, print that value. Do not print the word `return` unless the trace form asks for that label.

## Input

The program reads no input.

Do not call `input()`.

## Output

Print one line: the value that the program prints. That line is also the returned value of `add_down(7)`.

## Examples

### Example 1 — this exercise

Input:

The program reads no input.

Output:

Compute the lines by hand. This page does not show the output of the program in the task.

### Example 2 — a different call

`add_down(2)` returns `2`. That is not this exercise.

## Restrictions

- Work by hand before you run the shown program.
- Do not copy the shown program into `exercise.py`.
- Do not add a library.
- Do not use a dictionary, a set, or a tuple.

## Edge cases

- `add_down(1)` returns `1`.
- `add_down(0)` returns `0`.
- The base case is `n < 2`, not `n == 0`.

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

<details>
<summary>Show a hint</summary>

- The recursive call uses `n - 2`.
- The printed line is the returned value.

</details>

## Where you write

Edit `exercise.py`. Write the predicted lines inside `main()`. Leave the last lines that call `main()`.

Do not copy the shown program into `exercise.py`.

## How to submit

The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/03-functions/03-recursion/exercises/10-predict-a-different-stopping-sum
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

A passing test checks the printed lines. Work by hand before you run the shown program.

These public tests store the expected lines so they can check the result. A person who reads the test file can see those lines. They are not hidden.

## Common mistakes

- Every integer from 7 down is added without checking the step.
- The function is treated as if it stopped at 0 only.
- The returned value is not printed.

The subject page is [README.md](../../README.md).

---

Previous: [Predict Print Before and After](../09-predict-print-before-and-after/README.md) · Next: [Predict Digit Printing](../11-predict-digit-printing/README.md)
