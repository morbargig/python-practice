# Explain Greater Than

| | |
| --- | --- |
| Exercise ID | `py.m02.cmp.w01` |
| Activity | Explain the algorithm |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Explain why greater than is different from greater than or equal to. |
| Prerequisites | py.m02.cmp.d01 |

## Task

Explain why `10 > 10` is False and `10 >= 10` is True.

Use the two examples below. Do not run them first.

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
10 > 10 prints False
```

### Example 2

Input:

The program reads no input.

Output:

```text
10 >= 10 prints True
```

## Restrictions

- Use short sentences.
- Name both operators.

## Edge cases

- The two expressions use the same numbers and different operators.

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

- Say what each operator includes.
- An equal pair is the boundary.

## Test

From the repository root:

```bash
python -m pytest practices/02-control-flow/01-comparisons/exercises/09-explain-greater-than
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).
