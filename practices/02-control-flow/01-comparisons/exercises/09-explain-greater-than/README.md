# Explain Greater Than

Comparisons · Explain the algorithm · Easy

| | |
| --- | --- |
| Subject | Comparisons |
| Exercise ID | `py.m02.cmp.w01` |
| Activity | Explain the algorithm |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Explain why greater than is different from greater than or equal to. |
| Prerequisites | py.m02.cmp.d01 |

## Task

Explain why `10 > 10` is False and `10 >= 10` is True. Do not run the examples first.

This is a quiz. Choose answers. Do not write a program.

## Quiz

### q1

What is the result of `10 > 10`?

- `A`: True
- `B`: False
- `C`: 10
- `D`: An error

Choose exactly one option.

### q2

What is the result of `10 >= 10`?

- `A`: True
- `B`: False
- `C`: 10
- `D`: An error

Choose exactly one option.

### q3

Why are the two results different?

- `A`: `>` is True only when the left value is greater. `>=` is also True when the values are equal
- `B`: `>` and `>=` always give the same result
- `C`: `>=` is True only when the left value is greater
- `D`: Equal numbers make both comparisons False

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
`10 > 10` prints False. `10 >= 10` prints True.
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
python scripts/run_quiz.py practices/02-control-flow/01-comparisons/exercises/09-explain-greater-than
```

On some computers the command is `python3`.

Choose your answers in the window.

Your answers will be saved automatically in `answers.json`.

If a window cannot open, the same command uses the terminal.

Do not edit `answers.json` by hand.

## Check your answers

From the repository root:

```bash
python -m pytest practices/02-control-flow/01-comparisons/exercises/09-explain-greater-than
```

## Test

From the repository root:

```bash
python -m pytest practices/02-control-flow/01-comparisons/exercises/09-explain-greater-than
```

On Windows you can also use:

```bash
python3 -m pytest practices/02-control-flow/01-comparisons/exercises/09-explain-greater-than
```

A correct set of answers passes. A wrong answer fails. An unfinished answer fails.

This is low-stakes practice. The public tests store the expected choices so they can grade correctness. A person who reads `test_exercise.py` can see those choices. They are not hidden.

The subject page is [README.md](../../README.md).

---

Previous: [Fix a Comparison](../08-fix-a-comparison/README.md) · Next: End
