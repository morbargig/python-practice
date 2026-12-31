# Fix Print Instead of Return

Parameters and Return · Find and fix a bug · Intermediate

| | |
| --- | --- |
| Subject | Parameters and Return |
| Exercise ID | `py.m03.param.d01` |
| Activity | Find and fix a bug |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Return the sum so the caller receives the value. |
| Prerequisites | py.m03.param.c01 |

## Task

`add` should return the sum of `left` and `right`. `main` stores that value in `result` and prints `result`.

Read `buggy.py`. `add` prints the sum and does not return it. `result` then stores `None`, and `main` prints `None` after the sum.

Write the fixed program in `exercise.py`. Keep the signature `add(left, right)`. Keep `main` as it is in the starter.

## Input

The program reads no input.

Do not call `input()`.

## Output

`add(2, 3)` returns `5`. The program prints one line: `5`.

## Examples

### Example 1

Returned value of `add(2, 3)`:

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

`add(-4, 1)` returns `-3`.

## Restrictions

- Return the sum from `add`.
- Do not print inside `add`.
- Do not change the lines in `main`.
- Do not use a list.
- Do not add a library.

## Edge cases

- The program prints one line, not two.
- A negative sum is returned as a negative integer.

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

- Read what `buggy.py` prints.
- `main` already prints `result`.

</details>

## Where you write

Read `buggy.py`. Write the fix in `exercise.py`. Change `add`. Leave `main` as it is.

## How to submit

The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/03-functions/02-parameters-and-return/exercises/06-fix-print-instead-of-return
```

A test failure names the check, the expected value, the returned value, a hint, and a page to review.

## Common mistakes

- The sum is still printed inside `add`.
- `add` returns the sum, and `main` is changed so nothing is printed.
- The starter line `raise NotImplementedError` is left in place.

The subject page is [README.md](../../README.md).

---

Previous: [Complete the Return](../05-complete-the-return/README.md) · Next: [Return a Sign Label](../07-return-a-sign-label/README.md)
