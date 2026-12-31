# Explain Print and Return

Parameters and Return · Explain the algorithm · Intermediate

| | |
| --- | --- |
| Subject | Parameters and Return |
| Exercise ID | `py.m03.param.w01` |
| Activity | Explain the algorithm |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Explain why print and return are different. |
| Prerequisites | py.m03.param.e05 |

## Task

Use this call: `result = add(2, 3)`.

```python
def add(left, right):
    print(left + right)
```

This is a quiz. Choose answers. Do not write a program.

## Quiz

### q1

What does `add(2, 3)` print with the given function?

- `A`: 5
- `B`: None
- `C`: 2 3
- `D`: Nothing

Choose exactly one option.

### q2

What value does `result = add(2, 3)` store with the given function?

- `A`: 5
- `B`: None
- `C`: 2
- `D`: 3

Choose exactly one option.

### q3

If `add` returns `left + right` and does not print, what does the caller receive?

- `A`: The caller receives 5
- `B`: The caller receives None
- `C`: The caller receives the printed line
- `D`: The caller receives both 2 and 3 as text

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
A printed line can appear even when the returned value is None.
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
python scripts/run_quiz.py practices/03-functions/02-parameters-and-return/exercises/10-explain-print-and-return
```

On some computers the command is `python3`.

Choose your answers in the window.

Your answers will be saved automatically in `answers.json`.

If a window cannot open, the same command uses the terminal.

Do not edit `answers.json` by hand.

## Check your answers

From the repository root:

```bash
python -m pytest practices/03-functions/02-parameters-and-return/exercises/10-explain-print-and-return
```

## Test

From the repository root:

```bash
python -m pytest practices/03-functions/02-parameters-and-return/exercises/10-explain-print-and-return
```

On Windows you can also use:

```bash
python3 -m pytest practices/03-functions/02-parameters-and-return/exercises/10-explain-print-and-return
```

A correct set of answers passes. A wrong answer fails. An unfinished answer fails.

This is low-stakes practice. The public tests store the expected choices so they can grade correctness. A person who reads `test_exercise.py` can see those choices. They are not hidden.

The subject page is [README.md](../../README.md).

---

Previous: [Read, Call, and Print](../09-read-call-and-print/README.md) · Next: [Bill with a Function](../11-bill-with-a-function/README.md)
