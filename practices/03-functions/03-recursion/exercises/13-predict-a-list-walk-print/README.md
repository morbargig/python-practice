# Predict a List Walk Print

Recursion · Predict the output · Intermediate

| | |
| --- | --- |
| Subject | Recursion |
| Exercise ID | `py.m14.rec.p07` |
| Activity | Predict the output |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Predict printed lines when a list walk prints after the recursive call. |
| Prerequisites | py.m14.rec.p06 |

## Task

Read this program. Do not copy it into `exercise.py`.

```python
def report(values, index):
    if index >= len(values):
        print("end")
        return
    report(values, index + 1)
    print(index, values[index])


report([9, 2, 7], 0)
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

`report([], 0)` prints `end`. That is not this exercise.

## Restrictions

- Work by hand before you run the shown program.
- Do not copy the shown program into `exercise.py`.
- Do not add a library.
- Do not use a dictionary, a set, or a tuple.

## Edge cases

- An empty list would print only `end`.
- A value is not an index.
- The base case uses `index >= len(values)`.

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

- Read whether each call prints before or after the next call.
- Trace the index from the first call to the base case.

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
python -m pytest practices/03-functions/03-recursion/exercises/13-predict-a-list-walk-print
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

A passing test checks the printed lines. Work by hand before you run the shown program.

These public tests store the expected lines so they can check the result. A person who reads the test file can see those lines. They are not hidden.

## Common mistakes

- The printed order is guessed from the first index only.
- The printed number is the element, and the index is missing.
- `end` is missing.

The subject page is [README.md](../../README.md).

---

Previous: [Predict Conditional Recursion](../12-predict-conditional-recursion/README.md) · Next: [Predict Two Function Calls](../14-predict-two-function-calls/README.md)
