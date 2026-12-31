# Explain Index and Character

Strings · Explain the algorithm · Intermediate

| | |
| --- | --- |
| Subject | Strings |
| Exercise ID | `py.m04.str.w01` |
| Activity | Explain the algorithm |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Explain why an index is not a character. |
| Prerequisites | py.m04.str.e03 |

## Task

Explain why `0` is not the same as `"c"` in this program.

```python
word = "code"
print(0)
print(word[0])
```

This is a quiz. Choose answers. Do not write a program.

## Quiz

### q1

What is `0` in this program?

- `A`: An index, the position number of the first character
- `B`: The first character of `"code"`
- `C`: The length of `"code"`
- `D`: The last character of `"code"`

Choose exactly one option.

### q2

What is `word[0]`?

- `A`: The character `"c"`
- `B`: The index 0
- `C`: The string `"code"`
- `D`: The character `"e"`

Choose exactly one option.

### q3

An index is the same thing as the character stored at that index.

- `T`: True
- `F`: False

Choose `T` or `F`.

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
`print(0)` writes 0. `print(word[0])` writes c.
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
python scripts/run_quiz.py practices/04-data-structures/strings/exercises/10-explain-index-and-character
```

On some computers the command is `python3`.

Choose your answers in the window.

Your answers will be saved automatically in `answers.json`.

If a window cannot open, the same command uses the terminal.

Do not edit `answers.json` by hand.

## Check your answers

From the repository root:

```bash
python -m pytest practices/04-data-structures/strings/exercises/10-explain-index-and-character
```

## Test

From the repository root:

```bash
python -m pytest practices/04-data-structures/strings/exercises/10-explain-index-and-character
```

On Windows you can also use:

```bash
python3 -m pytest practices/04-data-structures/strings/exercises/10-explain-index-and-character
```

A correct set of answers passes. A wrong answer fails. An unfinished answer fails.

This is low-stakes practice. The public tests store the expected choices so they can grade correctness. A person who reads `test_exercise.py` can see those choices. They are not hidden.

The subject page is [README.md](../../README.md).

---

Previous: [Build a New String Without Spaces](../09-build-without-spaces/README.md) · Next: [Reverse a Word](../11-reverse-a-word/README.md)
