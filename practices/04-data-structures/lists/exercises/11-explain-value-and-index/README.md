# Explain Value and Index

Lists · Explain the algorithm · Intermediate

| | |
| --- | --- |
| Subject | Lists |
| Exercise ID | `py.m04.list.w01` |
| Activity | Explain the algorithm |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Explain why a value is not an index. |
| Prerequisites | py.m04.list.e03 |

## Task

Explain why `0` is not the same as `4` in this program.

```python
numbers = [4, 7, 2]
print(0)
print(numbers[0])
```

This is a quiz. Choose answers. Do not write a program.

## Quiz

### q1

What is `0` in this program?

- `A`: An index, the position number of the first element
- `B`: The first element of the list
- `C`: The length of the list
- `D`: The last element of the list

Choose exactly one option.

### q2

What is `numbers[0]`?

- `A`: The element 4
- `B`: The index 0
- `C`: The list `[4, 7, 2]`
- `D`: The element 2

Choose exactly one option.

### q3

A value is the same thing as the index of that value.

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
`print(0)` writes 0. `print(numbers[0])` writes 4.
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
python scripts/run_quiz.py practices/04-data-structures/lists/exercises/11-explain-value-and-index
```

On some computers the command is `python3`.

Choose your answers in the window.

Your answers will be saved automatically in `answers.json`.

If a window cannot open, the same command uses the terminal.

Do not edit `answers.json` by hand.

## Check your answers

From the repository root:

```bash
python -m pytest practices/04-data-structures/lists/exercises/11-explain-value-and-index
```

## Test

From the repository root:

```bash
python -m pytest practices/04-data-structures/lists/exercises/11-explain-value-and-index
```

On Windows you can also use:

```bash
python3 -m pytest practices/04-data-structures/lists/exercises/11-explain-value-and-index
```

A correct set of answers passes. A wrong answer fails. An unfinished answer fails.

This is low-stakes practice. The public tests store the expected choices so they can grade correctness. A person who reads `test_exercise.py` can see those choices. They are not hidden.

The subject page is [README.md](../../README.md).

---

Previous: [Add and Remove the Last Element](../10-add-and-remove-the-last/README.md) · Next: [Keep Even Values](../12-keep-even-values/README.md)
