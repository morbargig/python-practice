# Complete a Comparison

Control Flow · Complete the code · Easy

| | |
| --- | --- |
| Subject | Comparisons |
| Exercise ID | `py.m02.cmp.c01` |
| Activity | Complete the code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Choose >= for greater than or equal to. |
| Prerequisites | py.m02.cmp.t01 |

## Task

Read two integers. Print whether the first is greater than or equal to the second.

The reads are the start of the program. Add the comparison and the print.

```python
left = int(input())
right = int(input())
```

## Input

Line 1 is the first integer. Line 2 is the second integer.

`exercise.py` already reads those lines. Do not call `input()` again.

## Output

Print `True` or `False`.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
5
5
```

Output:

```text
True
```

### Example 2

Input:

```text
4
6
```

Output:

```text
False
```

## Restrictions

- Do not use a list.
- Do not add a library.
- Do not use if, elif, or else. Print the Boolean result.

## Edge cases

- Equal values need `>=`, not `>`.
- A smaller first value prints False.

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

- `>=` includes the equal case.
- `>` does not.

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
python -m pytest practices/02-control-flow/01-comparisons/exercises/07-complete-a-comparison
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Trace a Comparison](../06-trace-a-comparison/README.md) · Next: [Fix a Comparison](../08-fix-a-comparison/README.md)
