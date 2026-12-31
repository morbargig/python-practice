# 25 — Explain 83 and 11

Type Conversion · Explain the algorithm · Easy

| | |
| --- | --- |
| Subject | Type Conversion |
| Exercise ID | `py.l01.w01` |
| Activity | Explain the algorithm |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Explain the difference between string join and integer addition. |
| Prerequisites | py.l01.p02 |

## Task

Read this program. Say why the first line prints 83 and why the second line prints 11.

```python
print("8" + "3")
print(int("8") + int("3"))
```

This is a quiz. Choose answers. Do not write a program.

## Quiz

### q1

What does the first line print?

- `A`: 11
- `B`: 83
- `C`: 8 3
- `D`: An error

Choose exactly one option.

### q2

Why does the first line print that result?

- `A`: `+` joins the two strings `"8"` and `"3"`
- `B`: `+` adds the integers 8 and 3
- `C`: `print` converts both values to integers first
- `D`: Python ignores the quotes and adds the digits

Choose exactly one option.

### q3

What does the second line print?

- `A`: 83
- `B`: 11
- `C`: "8" + "3"
- `D`: An error

Choose exactly one option.

### q4

Why does the second line print that result?

- `A`: `int()` converts each string to an integer, then `+` adds the integers
- `B`: `int()` joins the two strings
- `C`: `print` always adds numbers
- `D`: The second line still concatenates text

Choose exactly one option.

## Input

The program reads no input.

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
The quotes are part of the reason. The quotes are not part of the printed text.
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
python scripts/run_quiz.py practices/01-python-basics/04-type-conversion/exercises/03-explain-text-and-number
```

On some computers the command is `python3`.

Choose your answers in the window.

Your answers will be saved automatically in `answers.json`.

If a window cannot open, the same command uses the terminal.

Do not edit `answers.json` by hand.

## Check your answers

From the repository root:

```bash
python -m pytest practices/01-python-basics/04-type-conversion/exercises/03-explain-text-and-number
```

## Test

From the repository root:

```bash
python -m pytest practices/01-python-basics/04-type-conversion/exercises/03-explain-text-and-number
```

On Windows you can also use:

```bash
python3 -m pytest practices/01-python-basics/04-type-conversion/exercises/03-explain-text-and-number
```

A correct set of answers passes. A wrong answer fails. An unfinished answer fails.

This is low-stakes practice. The public tests store the expected choices so they can grade correctness. A person who reads `test_exercise.py` can see those choices. They are not hidden.

The subject page is [README.md](../../README.md).

---

Previous: [Predict str and int](../05-predict-str-and-int/README.md) · Next: [19 — Fix a Joined Sum](../02-debug-joined-text/README.md)
