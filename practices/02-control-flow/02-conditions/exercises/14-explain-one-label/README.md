# Explain One Label

Conditions · Explain the algorithm · Intermediate

| | |
| --- | --- |
| Subject | Conditions |
| Exercise ID | `py.m02.cond.w01` |
| Activity | Explain the algorithm |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Explain why overlapping conditions print too many labels. |
| Prerequisites | py.m02.cond.e09 |

## Task

A score of 90 is greater than or equal to 90, 75, and 60. Use score 90 and score 59.

This is a quiz. Choose answers. Do not write a program.

## Quiz

### q1

Why can three separate `if` tests print three labels for score 90?

- `A`: Each `if` is a separate condition, so every matching branch can run
- `B`: `if` stops after the first True condition
- `C`: Score 90 matches none of the tests
- `D`: Python prints a label only when every `if` is False

Choose exactly one option.

### q2

Why does `elif` print one label for score 90?

- `A`: `elif` runs only when the earlier condition was False, so later matching tests are skipped
- `B`: `elif` runs every matching branch
- `C`: `elif` ignores the score
- `D`: `elif` prints a label only for score 59

Choose exactly one option.

### q3

What happens for score 59 when the pass tests use `>= 90`, `>= 75`, and `>= 60`?

- `A`: None of the pass conditions match, so the Fail branch can run
- `B`: All three pass conditions match
- `C`: Only `>= 90` matches
- `D`: Score 59 is greater than or equal to 60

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
90 is one label: Excellent. 59 is one label: Fail.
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
python scripts/run_quiz.py practices/02-control-flow/02-conditions/exercises/14-explain-one-label
```

On some computers the command is `python3`.

Choose your answers in the window.

Your answers will be saved automatically in `answers.json`.

If a window cannot open, the same command uses the terminal.

Do not edit `answers.json` by hand.

## Check your answers

From the repository root:

```bash
python -m pytest practices/02-control-flow/02-conditions/exercises/14-explain-one-label
```

## Test

From the repository root:

```bash
python -m pytest practices/02-control-flow/02-conditions/exercises/14-explain-one-label
```

On Windows you can also use:

```bash
python3 -m pytest practices/02-control-flow/02-conditions/exercises/14-explain-one-label
```

A correct set of answers passes. A wrong answer fails. An unfinished answer fails.

This is low-stakes practice. The public tests store the expected choices so they can grade correctness. A person who reads `test_exercise.py` can see those choices. They are not hidden.

The subject page is [README.md](../../README.md).

---

Previous: [Triangle Check](../13-triangle-check/README.md) · Next: [Leap Year](../15-leap-year/README.md)
