# Fix a Comparison

Control Flow · Find and fix a bug · Easy

| | |
| --- | --- |
| Subject | Comparisons |
| Exercise ID | `py.m02.cmp.d01` |
| Activity | Find and fix a bug |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Replace >= when the task says greater than. |
| Prerequisites | py.m02.cmp.c01 |

## Task

Read one integer. Print whether it is greater than 10. A value equal to 10 is not greater than 10.

Read `buggy.py`. Write the fixed program in `exercise.py`.

## Input

Line 1 is an integer.

Call `input()` with no message inside the parentheses.

## Output

Print `True` or `False`.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
11
```

Output:

```text
True
```

### Example 2

Input:

```text
10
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

- 10 is the boundary. It is not greater than 10.
- A negative number is not greater than 10.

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

- Greater than does not include the equal value.
- Look at the operator in `buggy.py`.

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
python -m pytest practices/02-control-flow/01-comparisons/exercises/08-fix-a-comparison
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Complete a Comparison](../07-complete-a-comparison/README.md) · Next: [Explain Greater Than](../09-explain-greater-than/README.md)
