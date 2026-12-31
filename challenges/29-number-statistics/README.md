# Number Statistics

Combined challenges · Combined challenge · Advanced

| | |
| --- | --- |
| Subject | Combined challenge |
| Exercise ID | `py.m02.m01` |
| Activity | Combined challenge |
| Difficulty | Advanced |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Print the sum, average, minimum, and maximum of N integers. |
| Prerequisites | py.m02.cnt.w01 |

## Task

Read N, then N integers. N is at least 1. Print four lines: the sum, the average with two digits after the decimal point, the minimum, and the maximum. Start the minimum and the maximum from the first value.

## Input

Line 1 is N. The next N lines are integers.

Call `input()` with no message inside the parentheses.

## Output

Print four lines: `sum`, `average`, `smallest`, and `largest`. Use one `print` for the name and the value. The comma between them adds one space. Do not join them with `+`. Print the average with `print("average", f"{average:.2f}")`.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
3
-2
5
5
```

Output:

```text
sum 8
average 2.67
smallest -2
largest 5
```

### Example 2

Input:

```text
1
4
```

Output:

```text
sum 4
average 4.00
smallest 4
largest 4
```

## Restrictions

- Do not use a list.
- Do not add a library.
- Do not use sum(), min(), or max().
- Do not use math.

## Edge cases

- One value is the sum, the average, the minimum, and the maximum.
- Negative values can be the minimum.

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

- Read the first value before the loop.
- Add the later values and compare them.

</details>

## How to submit

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest challenges/29-number-statistics
```

A test failure shows the input, the expected output, and the output your program printed.

The module page is [Control Flow](../../practices/02-control-flow/README.md).

---

Previous: [28 — Cost and Change](../28-combined-cost-and-change/README.md) · Next: [Positive and Negative Numbers](../30-positive-and-negative-numbers/README.md)
