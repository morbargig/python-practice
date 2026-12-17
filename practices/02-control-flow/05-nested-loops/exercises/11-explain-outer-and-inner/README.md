# Explain Outer and Inner

| | |
| --- | --- |
| Exercise ID | `py.m02.nest.w01` |
| Activity | Explain the algorithm |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Explain which variable changes faster. |
| Prerequisites | py.m02.nest.e07 |

## Task

Explain the outer loop and the inner loop.

Use a rectangle of 2 rows and 3 stars.

Say which loop changes the row, which loop adds stars, and how many stars are printed in total.

Write the explanation in `answer.md`. Replace `Write your explanation here.` Pytest does not grade the words.

## Input

There is no program input.

Do not call `input()`.

## Output

Write the explanation under `Answer:` in `answer.md`.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

The program reads no input.

Output:

```text
***
***
```

### Example 2

Input:

The program reads no input.

Output:

```text
6
```

## Restrictions

- Use short sentences.
- Use the words outer and inner.

## Edge cases

- The inner loop finishes before the row changes.
- 2 times 3 is 6 stars.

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

- Say what stays the same during one inner loop.
- Then say what changes.

## Test

From the repository root:

```bash
python -m pytest practices/02-control-flow/05-nested-loops/exercises/11-explain-outer-and-inner
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).
