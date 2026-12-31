# Explain Define and Call

Defining Functions · Explain the algorithm · Intermediate

| | |
| --- | --- |
| Subject | Defining Functions |
| Exercise ID | `py.m03.def.w01` |
| Activity | Explain the algorithm |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Explain why def stores the steps and a call runs them. |
| Prerequisites | py.m03.def.e06 |

## Task

Read this program. Do not run it first. The program prints Start, then Note. If main never calls print_note, the program prints Start only.

```python
def print_note():
    print("Note")


def main():
    print("Start")
    print_note()


if __name__ == "__main__":
    main()
```

This is a quiz. Choose answers. Do not write a program.

## Quiz

### q1

Why do the indented lines of `print_note` not run at the `def` line?

- `A`: `def` stores the steps. It does not run them
- `B`: `def` runs the steps immediately
- `C`: `print` cannot appear inside a function
- `D`: The function name is missing parentheses, so Python skips the file

Choose exactly one option.

### q2

When do the indented lines of `print_note` run?

- `A`: When the function is called
- `B`: When the function is defined
- `C`: Only if `main` is missing
- `D`: Only after the program ends

Choose exactly one option.

### q3

What does this program print?

- `A`: Note, then Start
- `B`: Start, then Note
- `C`: Start only
- `D`: Note only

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
Defining print_note is not a call. A missing call does not print Note.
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
python scripts/run_quiz.py practices/03-functions/01-defining-functions/exercises/11-explain-define-and-call
```

On some computers the command is `python3`.

Choose your answers in the window.

Your answers will be saved automatically in `answers.json`.

If a window cannot open, the same command uses the terminal.

Do not edit `answers.json` by hand.

## Check your answers

From the repository root:

```bash
python -m pytest practices/03-functions/01-defining-functions/exercises/11-explain-define-and-call
```

## Test

From the repository root:

```bash
python -m pytest practices/03-functions/01-defining-functions/exercises/11-explain-define-and-call
```

On Windows you can also use:

```bash
python3 -m pytest practices/03-functions/01-defining-functions/exercises/11-explain-define-and-call
```

A correct set of answers passes. A wrong answer fails. An unfinished answer fails.

This is low-stakes practice. The public tests store the expected choices so they can grade correctness. A person who reads `test_exercise.py` can see those choices. They are not hidden.

The subject page is [README.md](../../README.md).

---

Previous: [Repeat a Block](../10-repeat-a-block/README.md) · Next: End
