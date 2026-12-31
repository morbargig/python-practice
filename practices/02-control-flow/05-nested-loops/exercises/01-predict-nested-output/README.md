# Predict Nested Output

Nested Loops · Predict the output · Easy

| | |
| --- | --- |
| Subject | Nested Loops |
| Exercise ID | `py.m02.nest.p01` |
| Activity | Predict the output |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Predict the inner loop for each outer pass. |
| Prerequisites | py.m02.while.w01 |

## Task

Read this program. Predict what it prints.

```python
for row in range(1, 3):
    for col in range(1, 3):
        print(row, col)
```

The inner loop finishes before the outer loop takes its next value.

Two smaller shapes, so you can see the order. They are not the program above.

One row and two columns prints `1 1` then `1 2`.

Two rows and one column prints `1 1` then `2 1`.

## Input

The program reads no input.

Do not call `input()`.

## Output

Print the same lines the program would print.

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

A program with one row and two columns prints:

```text
1 1
1 2
```

That is not the output of this exercise.

## Restrictions

- Work by hand before you run the shown program.
- Do not use a list.

## Edge cases

- The inner variable resets for each outer value.
- There are 2 times 2 lines.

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

- Hold the row still.
- Finish both columns.
- Then change the row.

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
python -m pytest practices/02-control-flow/05-nested-loops/exercises/01-predict-nested-output
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: Start · Next: [Rectangle of Stars](../02-rectangle-of-stars/README.md)
