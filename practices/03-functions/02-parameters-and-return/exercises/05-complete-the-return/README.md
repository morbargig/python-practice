# Complete the Return

Parameters and Return · Complete the code · Easy

| | |
| --- | --- |
| Subject | Parameters and Return |
| Exercise ID | `py.m03.param.c01` |
| Activity | Complete the code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Return a value that the function already stored. |
| Prerequisites | py.m03.param.t01 |

## Task

`add` is already started in `exercise.py`. It stores `left + right` in `total`.

The function does not return yet. Write the missing `return`.

Do not change the line that stores `total`. Do not change `main`.

## Input

The program reads no input.

Do not call `input()`.

## Output

`add(4, 1)` returns `5`. `main` prints `5`.

## Examples

### Example 1

Returned value of `add(4, 1)`:

```text
5
```

Printed line:

```text
5
```

### Example 2

`add(0, 0)` returns `0`.

### Example 3

`add(2, -2)` returns `0`.

## Restrictions

- Keep the line `total = left + right`.
- Return `total`. Do not print inside `add`.
- Do not use a list.
- Do not add a library.

## Edge cases

- Two zeros return `0`.
- A positive value and a negative value can return `0`.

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

- `total` already holds the sum.
- Replace `raise NotImplementedError` with the return line.

</details>

## Where you write

Edit `exercise.py`. Change only the unfinished line in `add`. Leave `main` as it is.

## How to submit

The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/03-functions/02-parameters-and-return/exercises/05-complete-the-return
```

A test failure names the check, the expected value, the returned value, a hint, and a page to review.

## Common mistakes

- `total` is printed and not returned.
- The return line is missing, so the starter still fails.
- `main` is changed, and the printed line no longer matches.

The subject page is [README.md](../../README.md).

---

Previous: [Trace a Returned Sum](../04-trace-a-returned-sum/README.md) · Next: [Fix Print Instead of Return](../06-fix-print-instead-of-return/README.md)
