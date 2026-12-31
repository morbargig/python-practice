# Explain the Maximum Start

Basic Counters and Accumulators · Explain the algorithm · Intermediate

| | |
| --- | --- |
| Subject | Basic Counters and Accumulators |
| Exercise ID | `py.m02.cnt.w01` |
| Activity | Explain the algorithm |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Explain why a maximum of negative numbers cannot start at zero. |
| Prerequisites | py.m02.cnt.e12 |

## Task

The values are -5 and -1. Do not use max().

This is a quiz. Choose answers. Do not write a program.

## Quiz

### q1

If the largest starts at 0, what happens for -5 and -1?

- `A`: The program prints 0, which is greater than both values
- `B`: The program prints -1, because 0 is ignored
- `C`: The program prints -5
- `D`: The program cannot compare negative numbers

Choose exactly one option.

### q2

What is a correct start for -5 and -1?

- `A`: Start at 0
- `B`: Start at the first value, -5
- `C`: Start at 1
- `D`: Start at 100

Choose exactly one option.

### q3

What is a correct start for 3 and 1?

- `A`: Start at the first value, 3
- `B`: Start at -1
- `C`: The start must be 0 for positive values
- `D`: Start at 1 and never compare 3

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
The largest of -5 and -1 is -1. The largest of 3 and 1 is 3.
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
python scripts/run_quiz.py practices/02-control-flow/06-basic-counters/exercises/18-explain-the-maximum-start
```

On some computers the command is `python3`.

Choose your answers in the window.

Your answers will be saved automatically in `answers.json`.

If a window cannot open, the same command uses the terminal.

Do not edit `answers.json` by hand.

## Check your answers

From the repository root:

```bash
python -m pytest practices/02-control-flow/06-basic-counters/exercises/18-explain-the-maximum-start
```

## Test

From the repository root:

```bash
python -m pytest practices/02-control-flow/06-basic-counters/exercises/18-explain-the-maximum-start
```

On Windows you can also use:

```bash
python3 -m pytest practices/02-control-flow/06-basic-counters/exercises/18-explain-the-maximum-start
```

A correct set of answers passes. A wrong answer fails. An unfinished answer fails.

This is low-stakes practice. The public tests store the expected choices so they can grade correctness. A person who reads `test_exercise.py` can see those choices. They are not hidden.

The subject page is [README.md](../../README.md).

---

Previous: [Statistics Until Zero](../17-statistics-until-zero/README.md) · Next: End
