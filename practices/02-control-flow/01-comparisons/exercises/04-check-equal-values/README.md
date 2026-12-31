# Check Equal Values

Control Flow · Write code · Easy

| | |
| --- | --- |
| Subject | Comparisons |
| Exercise ID | `py.m02.cmp.e02` |
| Activity | Write code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Use == to test whether two integers are equal. |
| Prerequisites | py.m02.cmp.e01 |

## Task

Read two integers. Print whether they are equal.

## Input

Line 1 is the first integer. Line 2 is the second integer.

Call `input()` with no message inside the parentheses.

## Output

Print `True` or `False`.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
4
4
```

Output:

```text
True
```

### Example 2

Input:

```text
4
5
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

- 0 and 0 are equal.
- Two equal negative numbers are equal.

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

- Use `==`.
- One `=` stores a value. It does not compare.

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
python -m pytest practices/02-control-flow/01-comparisons/exercises/04-check-equal-values
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Compare Two Numbers](../03-compare-two-numbers/README.md) · Next: [Check a Positive Number](../05-check-a-positive-number/README.md)
