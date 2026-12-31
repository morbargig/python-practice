# Explain a Boolean List Function

Recursion · Explain the algorithm · Advanced

| | |
| --- | --- |
| Subject | Recursion |
| Exercise ID | `py.m14.rec.w04` |
| Activity | Explain the algorithm |
| Difficulty | Advanced |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Identify which list inputs make a recursive check return True or False. |
| Prerequisites | py.m14.rec.w03 |

## Task

Read this function. Do not change it.

```python
def check(values, index):
    if index + 1 >= len(values):
        return True
    if values[index] > values[index + 1]:
        return False
    return check(values, index + 1)
```

Print the structured lines named on this page. Then answer the quiz.

Print and return stay different. A returned value is not printed unless you print it.

## Quiz

### q1

Which inputs cause `check` to return True?

- `A`: A list in which no element is greater than the next element, including an empty list or a one-element list
- `B`: Only a strictly decreasing list
- `C`: Only a list with different neighbors
- `D`: Only a list whose first element is greater than the last element

Choose exactly one option.

### q2

Which inputs cause `check` to return False?

- `A`: A list that has at least one pair where the left element is greater than the next element
- `B`: A list with two equal neighbors
- `C`: An empty list
- `D`: A strictly increasing list

Choose exactly one option.

### q3

Equal neighbors make `check` return False.

- `T`: True
- `F`: False

Choose `T` or `F`.

## Input

The program reads no input.

Do not call `input()`.

## Output

Print the structured lines from `exercise.py`. Save the quiz choices in `answers.json`.

## Examples

### Example 1 — this exercise

Input:

The program reads no input.

Output:

Compute the structured lines by hand. This page does not show those lines.

## Restrictions

- Work by hand before you run the shown function.
- Keep the structured labels named on this page.
- Do not add a library.

## Edge cases

- Read the base case before you trace a call.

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

## Where you write

Edit `exercise.py`. Write the structured print lines inside `main()`. Leave the last lines that call `main()`.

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
python scripts/run_quiz.py practices/03-functions/03-recursion/exercises/22-explain-a-boolean-list-function
```

On some computers the command is `python3`.

Choose your answers in the window.

Your answers will be saved automatically in `answers.json`.

If a window cannot open, the same command uses the terminal.

Do not edit `answers.json` by hand.

## Check your answers

From the repository root:

```bash
python -m pytest practices/03-functions/03-recursion/exercises/22-explain-a-boolean-list-function
```

## Test

From the repository root:

```bash
python -m pytest practices/03-functions/03-recursion/exercises/22-explain-a-boolean-list-function
```

On Windows you can also use:

```bash
python3 -m pytest practices/03-functions/03-recursion/exercises/22-explain-a-boolean-list-function
```

Pytest checks the structured printed lines and the quiz answers.

These public tests store the expected lines and choices so they can check the result. A person who reads the test file can see those values. They are not hidden.

The subject page is [README.md](../../README.md).

---

Previous: [Explain a List Function](../21-explain-a-list-function/README.md) · Next: [Explain a List Walk Function](../23-explain-a-list-walk-function/README.md)
