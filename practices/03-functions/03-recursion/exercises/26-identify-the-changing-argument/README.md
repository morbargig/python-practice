# Identify the Changing Argument

Functions · Predict the output · Beginner

| | |
| --- | --- |
| Subject | Recursion |
| Exercise ID | `py.m14.rec.p10` |
| Activity | Predict the output |
| Difficulty | Beginner |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Identify which argument moves a recursive call toward the base case. |
| Prerequisites | py.m14.rec.p09 |

## Task

Read this code. Do not copy it into `exercise.py`.

```python
def walk(values, index, total):
    if index == len(values):
        return total
    return walk(values, index + 1, total + values[index])
```

The first call is `walk([4, 1], 0, 0)`.

Choose the argument that moves the call toward the base case. Exactly one choice is correct.

1. `values`
2. `index`
3. `total`
4. `len(values)`

Then trace the returned value of `walk([4, 1], 0, 0)`.

Print two lines, in this form:

```text
choice NUMBER
returned VALUE
```

Print and return stay different.

## Input

The program reads no input.

Do not call `input()`.

## Output

Print the two structured lines.

## Examples

### Example 1 — this exercise

Input:

The program reads no input.

Output:

Compute the structured lines by hand. This page does not show those lines.

### Example 2 — a different call

`walk([], 0, 0)` returns `0`. That call is not the structured answer.

## Restrictions

- Work by hand before you run the shown code.
- Keep the structured labels named on this page.
- Do not add a library.
- Do not use a dictionary, a set, or a tuple.

## Edge cases

- `values` stays the same list.
- Read the base-case test.
- An empty list uses the base case on the first call.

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

- Read the base-case test.
- See which argument in that test changes on the recursive call.

</details>

## Where you write

Edit `exercise.py`. Write the structured print lines inside `main()`. Leave the last lines that call `main()`.

## How to submit

The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/03-functions/03-recursion/exercises/26-identify-the-changing-argument
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

These public tests store the expected lines so they can check the result. A person who reads the test file can see those lines. They are not hidden.

## Common mistakes

- The choice number is missing.
- The returned value is missing.
- The labels are missing.

The subject page is [README.md](../../README.md).

---

Previous: [Identify the Base Case](../25-identify-the-base-case/README.md) · Next: [Determine When Recursion Stops](../27-determine-when-recursion-stops/README.md)
