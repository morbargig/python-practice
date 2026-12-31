# Predict Two Function Calls

Functions · Predict the output · Advanced

| | |
| --- | --- |
| Subject | Recursion |
| Exercise ID | `py.m14.rec.p08` |
| Activity | Predict the output |
| Difficulty | Advanced |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Predict the printed order when two functions call each other. |
| Prerequisites | py.m14.rec.p07 |

## Task

Read this program. Do not copy it into `exercise.py`.

```python
def first(n):
    if n == 0:
        print("base")
        return
    print("first", n)
    second(n - 1)
    print("back", n)


def second(n):
    print("second", n)
    if n > 1:
        first(n - 1)


first(3)
```

Predict what this program prints. Print only those lines.

Print and return stay different. If the program prints a returned value, print that value. Do not print the word `return` unless the trace form asks for that label.

## Input

The program reads no input.

Do not call `input()`.

## Output

Print the same lines the program would print. Keep the spaces.

## Examples

### Example 1 — this exercise

Input:

The program reads no input.

Output:

Compute the lines by hand. This page does not show the output of the program in the task.

### Example 2 — a different call

`second(0)` prints `second 0`. That is not the full program.

## Restrictions

- Work by hand before you run the shown program.
- Do not copy the shown program into `exercise.py`.
- Do not add a library.
- Do not use a dictionary, a set, or a tuple.

## Edge cases

- `second(0)` prints and does not call `first`.
- Read which `back` lines wait until a later call returns.
- A printed label is not a returned value.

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

- `first` prints, then calls `second`.
- `second` prints, then may call `first`.
- A `back` line waits until the later call returns.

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
python -m pytest practices/03-functions/03-recursion/exercises/14-predict-two-function-calls
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

A passing test checks the printed lines. Work by hand before you run the shown program.

These public tests store the expected lines so they can check the result. A person who reads the test file can see those lines. They are not hidden.

## Common mistakes

- The back lines are written in the wrong order.
- `second(0)` is treated as a call to `first(0)`.
- Only the `first` lines are printed.

The subject page is [README.md](../../README.md).

---

Previous: [Predict a List Walk Print](../13-predict-a-list-walk-print/README.md) · Next: [Trace Recursive Calls](../15-trace-recursive-calls/README.md)
