# 22 — Complete the Difference

Arithmetic Operators · Complete the code · Easy

| | |
| --- | --- |
| Subject | Arithmetic Operators |
| Exercise ID | `py.l01.c01` |
| Activity | Complete the code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Finish a program that subtracts two integers. |
| Prerequisites | py.l01.e03 |

## Task

The two integers are already read in `exercise.py`. Print the first integer minus the second integer. Replace `raise NotImplementedError` with your line.

## Input

Line 1 is the first integer. Line 2 is the second integer. A value may be negative or zero.

`exercise.py` already reads those lines. Do not call `input()` again.

## Output

Print one integer.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
10
3
```

Output:

```text
7
```
### Example 2

Input:

```text
3
10
```

Output:

```text
-7
```

## Restrictions

- Use `-`. Do not use a list or a loop.

## Edge cases

- 0 and 0. The difference is 0.
- -2 and -5. The difference is 3.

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

- Subtract means the second value is taken away from the first.

</details>

## How to submit

`exercise.py` already reads the input. Replace `raise NotImplementedError` with the missing lines.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/01-python-basics/05-arithmetic/exercises/07-complete-difference
```

A test failure shows the input, the expected output, and the output your program printed.

The study guide is [study-guide.md](../../../study-guide.md).

---

Previous: [27 — Greeting and Next Year](../../../../../challenges/27-combined-greeting-and-age/README.md) · Next: [05 — Calculate Rectangle Area](../02-rectangle-area/README.md)
