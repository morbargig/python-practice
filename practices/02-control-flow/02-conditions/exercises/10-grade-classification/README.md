# Grade Classification

Control Flow · Write code · Intermediate

| | |
| --- | --- |
| Subject | Conditions |
| Exercise ID | `py.m02.cond.e07` |
| Activity | Write code |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Use mutually exclusive branches for grade boundaries. |
| Prerequisites | py.m02.cond.e06 |

## Task

Read one integer score from 0 to 100. Print one label.

- 0 to 59: `Fail`
- 60 to 74: `Pass`
- 75 to 89: `Good`
- 90 to 100: `Excellent`

Each end belongs to the band that names it. 60 is Pass, not Fail. 90 is Excellent, not Good.

## Input

Line 1 is a score from 0 to 100.

Call `input()` with no message inside the parentheses.

## Output

Print `Fail`, `Pass`, `Good`, or `Excellent`.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
59
```

Output:

```text
Fail
```

### Example 2

Input:

```text
90
```

Output:

```text
Excellent
```

## Restrictions

- Do not use a list.
- Do not add a library.
- Print only one label.
- Use `elif` so the bands do not overlap.

## Edge cases

- 59 and 60 are different labels.
- 89 and 90 are different labels.
- 100 is Excellent.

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

- Test the highest band first.
- A later `elif` runs only when the earlier tests are False.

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
python -m pytest practices/02-control-flow/02-conditions/exercises/10-grade-classification
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Largest of Three](../09-largest-of-three/README.md) · Next: [Divisible by Both](../11-divisible-by-both/README.md)
