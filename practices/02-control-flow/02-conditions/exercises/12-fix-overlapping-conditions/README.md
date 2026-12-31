# Fix Overlapping Conditions

Control Flow · Find and fix a bug · Intermediate

| | |
| --- | --- |
| Subject | Conditions |
| Exercise ID | `py.m02.cond.d01` |
| Activity | Find and fix a bug |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Make grade bands mutually exclusive. |
| Prerequisites | py.m02.cond.e08 |

## Task

Read one score from 0 to 100. Print one grade label.

Use the same bands as Grade Classification: Fail, Pass, Good, and Excellent.

The program in `buggy.py` can print more than one label. Write a program that prints one label.

Read `buggy.py`. Write the fixed program in `exercise.py`.

## Input

Line 1 is a score from 0 to 100.

Call `input()` with no message inside the parentheses.

## Output

Print one of `Fail`, `Pass`, `Good`, or `Excellent`.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
90
```

Output:

```text
Excellent
```

### Example 2

Input:

```text
59
```

Output:

```text
Fail
```

## Restrictions

- Do not use a list.
- Do not add a library.
- Print only one label.

## Edge cases

- 90 must not also print Good or Pass.
- 60 must print only Pass.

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

- Separate `if` tests can all be True.
- `elif` runs only when the earlier test is False.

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
python -m pytest practices/02-control-flow/02-conditions/exercises/12-fix-overlapping-conditions
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Divisible by Both](../11-divisible-by-both/README.md) · Next: [Triangle Check](../13-triangle-check/README.md)
