# Explain Outer and Inner

Nested Loops · Explain the algorithm · Easy

| | |
| --- | --- |
| Subject | Nested Loops |
| Exercise ID | `py.m02.nest.w01` |
| Activity | Explain the algorithm |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Explain which variable changes faster. |
| Prerequisites | py.m02.nest.e07 |

## Task

Use a rectangle of 2 rows and 3 stars. Say which loop changes the row, which loop adds stars, and how many stars are printed in total.

This is a quiz. Choose answers. Do not write a program.

## Quiz

### q1

Which loop changes the row?

- `A`: The outer loop
- `B`: The inner loop
- `C`: Both loops change the row on every pass
- `D`: Neither loop changes the row

Choose exactly one option.

### q2

Which loop adds the stars in one row?

- `A`: The outer loop
- `B`: The inner loop
- `C`: The outer loop adds all stars before any row starts
- `D`: Stars are added only after both loops finish

Choose exactly one option.

### q3

How many stars are printed in total for 2 rows and 3 stars?

- `A`: 2
- `B`: 3
- `C`: 5
- `D`: 6

Choose exactly one option.

## Input

There is no program input.

Do not call `input()`.

## Output

Save the choices in `answers.json`.

## Examples

### Example 1

Input:

```text
(no input)
```

Output:

```text
The rectangle is two rows of `***`. The total is 6.
```

## Edge cases

- Read every question before you choose.
- An unfinished `answers.json` still has `null` values.

## Steps

1. Read the problem.
2. Identify the input.
3. Identify the output.
4. Design the algorithm.
5. Trace the algorithm by hand.
6. Write the code.
7. Test the result.
8. Check the edge cases.
9. Explain the solution.

## How to answer

1. Read the supplied Python code, if the page shows code.
2. Study each question in `quiz.json` and on this page.
3. Choose the correct answer.
4. Start the quiz and choose the answers in the window.
5. Run the test.
6. Review the feedback.
7. Retry when an answer is incorrect.

Leave a value as `null` until you choose. A single-choice or true-false answer is one option id, such as `"A"` or `"T"`. A multiple-select answer is a list of option ids, such as `["A", "C"]`. Order does not matter.

Do not write a program just to report a choice.

## Start the quiz

From the repository root:

```bash
python scripts/run_quiz.py practices/02-control-flow/05-nested-loops/exercises/11-explain-outer-and-inner
```

On some computers the command is `python3`.

Choose your answers in the window.

Your answers will be saved automatically in `answers.json`.

If a window cannot open, the same command uses the terminal.

Do not edit `answers.json` by hand.

## Check your answers

From the repository root:

```bash
python -m pytest practices/02-control-flow/05-nested-loops/exercises/11-explain-outer-and-inner
```

## Test

From the repository root:

```bash
python -m pytest practices/02-control-flow/05-nested-loops/exercises/11-explain-outer-and-inner
```

On Windows you can also use:

```bash
python3 -m pytest practices/02-control-flow/05-nested-loops/exercises/11-explain-outer-and-inner
```

A correct set of answers passes. A wrong answer fails. An unfinished answer fails.

This is low-stakes practice. The public tests store the expected choices so they can grade correctness. A person who reads `test_exercise.py` can see those choices. They are not hidden.

The subject page is [README.md](../../README.md).

---

Previous: [Print Coordinates](../10-print-coordinates/README.md) · Next: End
