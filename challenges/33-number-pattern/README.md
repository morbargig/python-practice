# Number Pattern

Combined challenges · Combined challenge · Intermediate

| | |
| --- | --- |
| Subject | Combined challenge |
| Exercise ID | `py.m02.m05` |
| Activity | Combined challenge |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Use a nested loop and a condition to build a pattern. |
| Prerequisites | py.m02.m04 |

## Task

Read N. If N is less than 1, print no lines. Otherwise print N rows. Row r has the integers 1 through r. When the integer is odd, print the integer. When it is even, print `.` instead. Separate the items with one space.

For N equal to 4 the lines are:

```text
1
1 .
1 . 3
1 . 3 .
```

## Input

Line 1 is N.

Call `input()` with no message inside the parentheses.

## Output

Print the pattern, or no lines.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
4
```

Output:

```text
1
1 .
1 . 3
1 . 3 .
```

### Example 2

Input:

```text
1
```

Output:

```text
1
```

## Restrictions

- Do not use a list.
- Do not add a library.
- Use for and range().
- Do not use while.
- Use a condition inside the inner loop.

## Edge cases

- The first row is only 1.
- An even column prints a dot.
- 0 prints no lines.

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

- The outer loop chooses how many items are in the row.
- Test the inner value with the remainder.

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
python -m pytest challenges/33-number-pattern
```

A test failure shows the input, the expected output, and the output your program printed.

The module page is [Control Flow](../../practices/02-control-flow/README.md).

---

Previous: [Increasing Input](../32-increasing-input/README.md) · Next: [Combined Loop Challenge](../34-combined-loop-challenge/README.md)
