# 16 — Trace Age Next Year

| | |
| --- | --- |
| Exercise ID | `py.l01.t01` |
| Activity | Trace table |
| Difficulty | Beginner |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Write each name and each value for a one-step calculation. |
| Prerequisites | py.l01.e04 |

## Task

Trace this algorithm by hand for age 17.

1. Store 17 in `age`.
2. Store `age + 1` in `next_age`.
3. Print `next_age`.

The form below uses a different age. It shows the labels only. Your trace uses age 17.

```text
age = 4
next_age = 5
print = 5
```

## Input

There is no input. The age is 17.

Do not call `input()`.

## Output

Print three lines. Use the same labels as the form.

Print only the result. Do not return it.

## Examples

No sample output is given for this task. Compute the output by hand. The task shows the program or the line labels.

## Restrictions

- Print the trace. Do not print only the final number.

## Edge cases

- The printed value and `next_age` are the same number in this trace.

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

- Write one line each time a variable gets a value.

## Starter

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
pytest practices/lesson-01/16-trace-next-year
```

A test failure shows the input, the expected output, and the output your program printed.

The study guide is [study-guide.md](../../../curriculum/modules/py.l01-variables-io/study-guide.md).
