# Trace a Comparison

Control Flow · Trace table · Easy

| | |
| --- | --- |
| Subject | Comparisons |
| Exercise ID | `py.m02.cmp.t01` |
| Activity | Trace table |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Print each stored number and each Boolean. |
| Prerequisites | py.m02.cmp.e03 |

## Task

Trace this program by hand. Use these names. Print `is_greater`, then `is_equal`. The check reads each stored object. Do not call `locals()`.

```python
left = 6
right = 6
is_greater = left > right
is_equal = left == right
print(is_greater)
print(is_equal)
```

When `left` is 3 and `right` is 1, the program prints:

```text
True
False
```

Your trace uses 6 and 6.

## Input

There is no input. The values are 6 and 6.

Do not call `input()`.

## Output

Print two lines: the greater-than result, then the equal result.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

The program reads no input.

Output:

```text
False
True
```

### Example 2

Input:

The program reads no input.

When `left` is 3 and `right` is 1, a program prints:

```text
True
False
```

That is not the output of this exercise.

## Restrictions

- Print `is_greater`, then `is_equal`. Do not print only one Boolean.
- Store the names named in the task. The check reads those names.
- Do not use a list.

## Edge cases

- Equal values make greater than False.
- Equal values make `==` True.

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

- Write a line when `left` is stored.
- Then write a line when `right` is stored.
- Then write each Boolean.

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
python -m pytest practices/02-control-flow/01-comparisons/exercises/06-trace-a-comparison
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Check a Positive Number](../05-check-a-positive-number/README.md) · Next: [Complete a Comparison](../07-complete-a-comparison/README.md)
