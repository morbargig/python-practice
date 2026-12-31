# Largest of Three

Control Flow · Write code · Intermediate

| | |
| --- | --- |
| Subject | Conditions |
| Exercise ID | `py.m02.cond.e06` |
| Activity | Write code |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Find the largest of three integers, including ties. |
| Prerequisites | py.m02.cond.e05 |

## Task

Read three integers. Print the largest value once. If several values are equal and largest, print that value once.

## Input

Each integer is on its own line.

Call `input()` with no message inside the parentheses.

## Output

Print one integer.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
3
9
4
```

Output:

```text
9
```

### Example 2

Input:

```text
5
5
5
```

Output:

```text
5
```

## Restrictions

- Do not use a list.
- Do not add a library.
- Do not use max().
- Do not use a loop.

## Edge cases

- A tie prints the value once.
- All three may be negative.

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

- Keep one name for the largest so far.
- Compare it with the next value.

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
python -m pytest practices/02-control-flow/02-conditions/exercises/09-largest-of-three
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Number Inside a Range](../08-number-inside-a-range/README.md) · Next: [Grade Classification](../10-grade-classification/README.md)
