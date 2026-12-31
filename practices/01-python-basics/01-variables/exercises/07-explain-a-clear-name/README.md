# Explain a Clear Name

Variables · Explain the algorithm · Easy

| | |
| --- | --- |
| Subject | Variables |
| Exercise ID | `py.m01.var.w01` |
| Activity | Explain the algorithm |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Say why a variable name should describe the value. |
| Prerequisites | py.m01.var.e02 |

## Task

A program keeps a test score. One student uses the name `s`. Another uses the name `score`.

This is a quiz. Choose answers. Do not write a program.

## Quiz

### q1

Which name is clearer for a stored test score?

- `A`: `s`, because a short name is always clearer
- `B`: `score`, because the name describes the stored value
- `C`: `s` and `score` are equally clear
- `D`: Neither name can store a score

Choose exactly one option.

### q2

Why should a variable name describe the value?

- `A`: Python requires every name to be at least five letters
- `B`: A descriptive name helps a reader know what the value means
- `C`: A descriptive name changes the stored number
- `D`: A short name cannot store an integer

Choose exactly one option.

### q3

A short name is clearer only because it is short.

- `T`: True
- `F`: False

Choose `T` or `F`.

## Input

There is no input.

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
A short name is not clearer only because it is short.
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
python scripts/run_quiz.py practices/01-python-basics/01-variables/exercises/07-explain-a-clear-name
```

On some computers the command is `python3`.

Choose your answers in the window.

Your answers will be saved automatically in `answers.json`.

If a window cannot open, the same command uses the terminal.

Do not edit `answers.json` by hand.

## Check your answers

From the repository root:

```bash
python -m pytest practices/01-python-basics/01-variables/exercises/07-explain-a-clear-name
```

## Test

From the repository root:

```bash
python -m pytest practices/01-python-basics/01-variables/exercises/07-explain-a-clear-name
```

On Windows you can also use:

```bash
python3 -m pytest practices/01-python-basics/01-variables/exercises/07-explain-a-clear-name
```

A correct set of answers passes. A wrong answer fails. An unfinished answer fails.

This is low-stakes practice. The public tests store the expected choices so they can grade correctness. A person who reads `test_exercise.py` can see those choices. They are not hidden.

The subject page is [README.md](../../README.md).

---

Previous: [Trace Four Names](../../../02-data-types/exercises/03-trace-four-names/README.md) · Next: [27 — Greeting and Next Year](../../../../../challenges/27-combined-greeting-and-age/README.md)
