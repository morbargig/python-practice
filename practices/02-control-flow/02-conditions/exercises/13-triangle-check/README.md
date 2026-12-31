# Triangle Check

Control Flow · Write code · Intermediate

| | |
| --- | --- |
| Subject | Conditions |
| Exercise ID | `py.m02.cond.e09` |
| Activity | Write code |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Combine boundary tests for three side lengths. |
| Prerequisites | py.m02.cond.d01 |

## Task

Read three integers. They are side lengths. Print `Yes` when every side is greater than zero and every side is less than the sum of the other two. Otherwise print `No`. A side equal to the sum of the other two is not a triangle.

## Input

Each side is on its own line.

Call `input()` with no message inside the parentheses.

## Output

Print `Yes` or `No`.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
3
4
5
```

Output:

```text
Yes
```

### Example 2

Input:

```text
1
2
3
```

Output:

```text
No
```

## Restrictions

- Do not use a list.
- Do not add a library.
- Use `and`.
- Do not use a loop.

## Edge cases

- 1 2 3 is not a triangle.
- A zero side is not a triangle.
- A negative side is not a triangle.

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

- Each side must be less than the other two added.
- Equal to the sum is not enough.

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
python -m pytest practices/02-control-flow/02-conditions/exercises/13-triangle-check
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Fix Overlapping Conditions](../12-fix-overlapping-conditions/README.md) · Next: [Explain One Label](../14-explain-one-label/README.md)
