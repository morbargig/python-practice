# Explain the Maximum Start

| | |
| --- | --- |
| Exercise ID | `py.m02.cnt.w01` |
| Activity | Explain the algorithm |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Explain why a maximum of negative numbers cannot start at zero. |
| Prerequisites | py.m02.cnt.e12 |

## Task

The values are -5 and -1.

Explain why starting the largest at 0 prints the wrong answer.

Then explain a correct start for those two values, and a correct start for 3 and 1.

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
-1
```

### Example 2

Input:

The program reads no input.

Output:

```text
3
```

## Restrictions

- Use short sentences.
- Do not use max().

## Edge cases

- 0 is greater than every negative value.
- The first real value is a safe start.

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

- Say what 0 does to a negative group.
- Say what the first value does.

## Test

From the repository root:

```bash
python -m pytest practices/02-control-flow/06-basic-counters/exercises/18-explain-the-maximum-start
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).
