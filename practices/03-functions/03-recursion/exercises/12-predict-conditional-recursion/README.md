# Predict Conditional Recursion

Recursion · Predict the output · Intermediate

| | |
| --- | --- |
| Subject | Recursion |
| Exercise ID | `py.m14.rec.p06` |
| Activity | Predict the output |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Predict printed lines when a recursive call depends on a condition. |
| Prerequisites | py.m14.rec.p05 |

## Task

Read this program. Do not copy it into `exercise.py`.

```python
def walk(n):
    if n <= 0:
        return
    if n % 2 == 0:
        print("even", n)
        walk(n - 1)
    else:
        print("odd", n)
        walk(n - 2)


walk(6)
```

Predict what this program prints. Print only those lines. The domain is an integer `n`.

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

`walk(1)` prints `odd 1`. That is not this exercise.

## Restrictions

- Work by hand before you run the shown program.
- Do not copy the shown program into `exercise.py`.
- Do not add a library.
- Do not use a dictionary, a set, or a tuple.

## Edge cases

- `walk(0)` prints nothing.
- Read the next call on the even branch.
- Read the next call on the odd branch.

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

- Check whether `n` is even or odd on each call.
- Read the next call on each branch.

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
python -m pytest practices/03-functions/03-recursion/exercises/12-predict-conditional-recursion
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

A passing test checks the printed lines. Work by hand before you run the shown program.

These public tests store the expected lines so they can check the result. A person who reads the test file can see those lines. They are not hidden.

## Common mistakes

- Every integer from 6 down is printed without checking the branch.
- The even branch and the odd branch use the same next call.
- The base case still prints a line.

The subject page is [README.md](../../README.md).

---

Previous: [Predict Digit Printing](../11-predict-digit-printing/README.md) · Next: [Predict a List Walk Print](../13-predict-a-list-walk-print/README.md)
