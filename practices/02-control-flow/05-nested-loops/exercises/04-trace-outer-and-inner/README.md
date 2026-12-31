# Trace Outer and Inner

Control Flow · Trace table · Easy

| | |
| --- | --- |
| Subject | Nested Loops |
| Exercise ID | `py.m02.nest.t01` |
| Activity | Trace table |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Record the outer variable and each inner value. |
| Prerequisites | py.m02.nest.e02 |

## Task

Trace two loops. The outer value stays the same until the inner loop finishes.

```python
for row in range(1, 3):
    for col in range(1, 3):
        print(row, col)
```

Use the names `row` and `col`. Print `row` and `col` on one line for every inner pass. The check reads each change of `row` and `col`.

One row and two columns looks like this:

```text
1 1
1 2
```

Your trace uses two rows and two columns.

Two rows and one column look like this:

```text
1 1
2 1
```

## Input

There is no input.

Do not call `input()`.

## Output

Print one line for each inner pass. Put one space between the row and the column.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

The program reads no input.

Output:

```text
1 1
1 2
2 1
2 2
```

### Example 2

Input:

The program reads no input.

A trace with one row and two columns prints:

```text
1 1
1 2
```

That is not the output of this exercise.

## Restrictions

- Print one pair per inner pass.
- Use the names `row` and `col`.
- Do not use a list.

## Edge cases

- The row changes only twice.
- Each row has two column values.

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

- Write the row before its columns.
- Reset the column for the next row.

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
python -m pytest practices/02-control-flow/05-nested-loops/exercises/04-trace-outer-and-inner
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Square of Numbers](../03-square-of-numbers/README.md) · Next: [Complete the Inner Loop](../05-complete-the-inner-loop/README.md)
