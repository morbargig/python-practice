# Predict Print After the Call

Recursion · Predict the output · Beginner

| | |
| --- | --- |
| Subject | Recursion |
| Exercise ID | `py.m14.rec.p02` |
| Activity | Predict the output |
| Difficulty | Beginner |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Predict the printed lines when a recursive function prints after it calls itself. |
| Prerequisites | py.m14.rec.p01 |

## Task

Read this program. Do not copy it into `exercise.py`.

```python
def show(n):
    if n == 0:
        print("end")
        return
    show(n - 1)
    print(n)


show(3)
```

Predict what this program prints. Print only those lines.

Print and return stay different. If the program prints a returned value, print that value. Do not print the word `return` unless the trace form asks for that label.

## Input

The program reads no input.

Do not call `input()`.

## Output

Print the same lines the program would print.

## Examples

### Example 1 — this exercise

Input:

The program reads no input.

Output:

Compute the lines by hand. This page does not show the output of the program in the task.

### Example 2 — a different call

A program that only calls `show(0)` prints `end`. That is not this exercise.

## Restrictions

- Work by hand before you run the shown program.
- Do not copy the shown program into `exercise.py`.
- Do not add a library.
- Do not use a dictionary, a set, or a tuple.

## Edge cases

- `show(0)` would print only `end`.
- Read whether each call prints before or after the next call.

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

- The first call waits until the later call returns.
- The base case prints first.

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
python -m pytest practices/03-functions/03-recursion/exercises/08-predict-print-after-the-call
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

A passing test checks the printed lines. Work by hand before you run the shown program.

These public tests store the expected lines so they can check the result. A person who reads the test file can see those lines. They are not hidden.

## Common mistakes

- The printed order is guessed from the first call only.
- `end` is missing.
- Print and return are treated as the same step.

The subject page is [README.md](../../README.md).

---

Previous: [Predict Print Before the Call](../07-predict-print-before-the-call/README.md) · Next: [Predict Print Before and After](../09-predict-print-before-and-after/README.md)
