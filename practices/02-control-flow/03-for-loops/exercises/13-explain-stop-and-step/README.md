# Explain Stop and Step

For Loops · Explain the algorithm · Easy

| | |
| --- | --- |
| Subject | For Loops |
| Exercise ID | `py.m02.for.w01` |
| Activity | Explain the algorithm |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Explain that range stops before the stop value. |
| Prerequisites | py.m02.for.e08 |

## Task

Explain why `range(1, 4)` prints 1, 2, and 3, not 4. Then explain the step in `range(2, 7, 2)`.

This is a quiz. Choose answers. Do not write a program.

## Quiz

### q1

Which values does `range(1, 4)` visit?

- `A`: 1, 2, 3, 4
- `B`: 1, 2, 3
- `C`: 0, 1, 2, 3
- `D`: 4 only

Choose exactly one option.

### q2

Why is 4 not visited by `range(1, 4)`?

- `A`: The stop value is not included
- `B`: 4 is less than the start value
- `C`: range never visits odd numbers
- `D`: The start value is not included

Choose exactly one option.

### q3

What does the step do in `range(2, 7, 2)`?

- `A`: It adds 2 after each value, so the loop visits 2, 4, and 6
- `B`: It stops at 2
- `C`: It visits every integer from 2 to 7, including 7
- `D`: It starts at 7 and counts down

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
`range(1, 4)` visits 1, 2, 3. `range(2, 7, 2)` visits 2, 4, 6.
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
python scripts/run_quiz.py practices/02-control-flow/03-for-loops/exercises/13-explain-stop-and-step
```

On some computers the command is `python3`.

Choose your answers in the window.

Your answers will be saved automatically in `answers.json`.

If a window cannot open, the same command uses the terminal.

Do not edit `answers.json` by hand.

## Check your answers

From the repository root:

```bash
python -m pytest practices/02-control-flow/03-for-loops/exercises/13-explain-stop-and-step
```

## Test

From the repository root:

```bash
python -m pytest practices/02-control-flow/03-for-loops/exercises/13-explain-stop-and-step
```

On Windows you can also use:

```bash
python3 -m pytest practices/02-control-flow/03-for-loops/exercises/13-explain-stop-and-step
```

A correct set of answers passes. A wrong answer fails. An unfinished answer fails.

This is low-stakes practice. The public tests store the expected choices so they can grade correctness. A person who reads `test_exercise.py` can see those choices. They are not hidden.

The subject page is [README.md](../../README.md).

---

Previous: [Loop and Condition](../12-loop-and-condition/README.md) · Next: End
