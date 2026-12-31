# Read, Call, and Print

Parameters and Return · Write code · Advanced

| | |
| --- | --- |
| Subject | Parameters and Return |
| Exercise ID | `py.m03.param.e05` |
| Activity | Write code |
| Difficulty | Advanced |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Read input in main, call a function with those values, and print the returned result. |
| Prerequisites | py.m03.param.e04 |

## Task

Write `add` and `main` in `exercise.py`. Keep this signature:

```python
def add(left, right):
```

`add` returns `left` plus `right`. Do not print inside `add`. Do not read input inside `add`.

`main` reads two integers, one on each line. It calls `add` with those two values. It prints the returned value.

Call `input()` with no message inside the parentheses.

## Input

Line 1 is the first integer.

Line 2 is the second integer.

## Output

Print one line: the sum.

## Examples

### Example 1

Input:

```text
2
3
```

Output:

```text
5
```

`add(2, 3)` returns `5`.

### Example 2

Input:

```text
0
0
```

Output:

```text
0
```

### Example 3

Input:

```text
-4
1
```

Output:

```text
-3
```

## Restrictions

- Keep the name `add` and the parameters `left` and `right`.
- `add` returns the sum. It does not print and it does not call `input()`.
- `main` reads the input, calls `add`, and prints the returned value.
- Do not use a list.
- Do not add a library.

## Edge cases

- Two zeros print `0`.
- A negative sum prints a negative integer.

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

- Convert each input line with `int()`.
- Store the returned value, then print it.

</details>

## Where you write

Edit `exercise.py`. Write `add` and `main`. Leave the last lines that call `main()`.

## How to submit

The unfinished functions raise `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/03-functions/02-parameters-and-return/exercises/09-read-call-and-print
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

## Common mistakes

- `add` reads the input, so the test call has no values to read.
- `main` prints nothing because the returned value was never printed.
- The two input lines are used in the wrong order. For this sum the order does not change the result, but the call should still match the two lines.

The subject page is [README.md](../../README.md).

---

Previous: [One Function Uses Another](../08-one-function-uses-another/README.md) · Next: [Explain Print and Return](../10-explain-print-and-return/README.md)
