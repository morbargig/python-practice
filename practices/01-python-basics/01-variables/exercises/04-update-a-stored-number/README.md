# Update a Stored Number

Python Basics · Write code · Easy

| | |
| --- | --- |
| Subject | Variables |
| Exercise ID | `py.m01.var.e01` |
| Activity | Write code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Store a new value in the same variable. |
| Prerequisites | py.l01.e04 |

## Task

Read one score. The score is a whole number. Store it in `score`. Add 5 and store the result back in `score`. Print `score`. The check reads both stored values.

## Input

One line. The line is the score.

Call `input()` with no message inside the parentheses.

## Output

Print one integer. It is the score plus 5.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
10
```

Output:

```text
15
```

### Example 2

Input:

```text
0
```

Output:

```text
5
```

## Restrictions

- Use one variable named `score`.
- Update that same variable. Do not use a second name for the result.
- Do not use a condition or a loop.

## Edge cases

- A score of 0 becomes 5.
- A negative score is allowed. Add 5 to it.

## Steps

1. Read the problem.
2. Identify the input.
3. Identify the expected output.
4. Divide the problem into small steps. An algorithm is those steps.
5. Trace the algorithm by hand.
6. Write the code.
7. Test the result.
8. Check the edge cases.
9. Explain the solution in your own words.

## How to submit

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/01-python-basics/01-variables/exercises/04-update-a-stored-number
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Calculate Age Next Year](../01-age-next-year/README.md) · Next: [Keep Two Values](../05-keep-two-values/README.md)
