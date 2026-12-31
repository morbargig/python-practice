# Number Inside a Range

Control Flow · Write code · Easy

| | |
| --- | --- |
| Subject | Conditions |
| Exercise ID | `py.m02.cond.e05` |
| Activity | Write code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Use and to test both ends of a range. |
| Prerequisites | py.m02.cond.t01 |

## Task

Read three integers: low, high, and value. Print `Yes` when value is greater than or equal to low and less than or equal to high. Otherwise print `No`. Both ends count as inside.

## Input

Line 1 is low. Line 2 is high. Line 3 is the value.

Call `input()` with no message inside the parentheses.

## Output

Print `Yes` or `No`.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
1
10
1
```

Output:

```text
Yes
```

### Example 2

Input:

```text
1
10
11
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

- Each end is inside.
- If low is greater than high, no value is inside.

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

- Both comparisons must be True.
- `and` is False when either comparison is False.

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
python -m pytest practices/02-control-flow/02-conditions/exercises/08-number-inside-a-range
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Trace a Boundary](../07-trace-a-boundary/README.md) · Next: [Largest of Three](../09-largest-of-three/README.md)
