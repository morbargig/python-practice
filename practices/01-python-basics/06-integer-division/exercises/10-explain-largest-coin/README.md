# 26 — Explain the Largest Coin

Integer Division and Remainder · Explain the algorithm · Advanced

| | |
| --- | --- |
| Subject | Integer Division and Remainder |
| Exercise ID | `py.l01.w02` |
| Activity | Explain the algorithm |
| Difficulty | Advanced |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Explain why the largest coin comes first. |
| Prerequisites | The study guide coin diagram. |

## Task

The change is 16. The rule is: use as many coins of 10 as possible, then as many coins of 5 as possible, then coins of 1.

This is a quiz. Choose answers. Do not write a program.

## Quiz

### q1

Using the rule, how many coins of 10, 5, and 1 make change for 16?

- `A`: 0 coins of 10, 3 coins of 5, and 1 coin of 1
- `B`: 1 coin of 10, 1 coin of 5, and 1 coin of 1
- `C`: 1 coin of 10, 0 coins of 5, and 6 coins of 1
- `D`: 0 coins of 10, 2 coins of 5, and 6 coins of 1

Choose exactly one option.

### q2

If coins of 5 come first, how many coins of 5, then 10, then 1 make change for 16?

- `A`: 1 coin of 5, 1 coin of 10, and 1 coin of 1
- `B`: 3 coins of 5, 0 coins of 10, and 1 coin of 1
- `C`: 2 coins of 5, 0 coins of 10, and 6 coins of 1
- `D`: 0 coins of 5, 1 coin of 10, and 6 coins of 1

Choose exactly one option.

### q3

Why does the rule start with coins of 10?

- `A`: Starting with the largest coin uses fewer coins for this change
- `B`: A coin of 10 cannot be used when the change is 16
- `C`: Coins of 5 always make fewer coins than coins of 10
- `D`: The rule starts with 10 because 16 is a multiple of 5

Choose exactly one option.

## Input

There is no input. The change is 16.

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
Use the change 16, not the worked example of 43.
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
python scripts/run_quiz.py practices/01-python-basics/06-integer-division/exercises/10-explain-largest-coin
```

On some computers the command is `python3`.

Choose your answers in the window.

Your answers will be saved automatically in `answers.json`.

If a window cannot open, the same command uses the terminal.

Do not edit `answers.json` by hand.

## Check your answers

From the repository root:

```bash
python -m pytest practices/01-python-basics/06-integer-division/exercises/10-explain-largest-coin
```

## Test

From the repository root:

```bash
python -m pytest practices/01-python-basics/06-integer-division/exercises/10-explain-largest-coin
```

On Windows you can also use:

```bash
python3 -m pytest practices/01-python-basics/06-integer-division/exercises/10-explain-largest-coin
```

A correct set of answers passes. A wrong answer fails. An unfinished answer fails.

This is low-stakes practice. The public tests store the expected choices so they can grade correctness. A person who reads `test_exercise.py` can see those choices. They are not hidden.

The subject page is [README.md](../../README.md).

---

Previous: [18 — Trace Change of 54](../07-trace-change/README.md) · Next: [10 — Calculate Change Using Coins](../02-change-in-coins/README.md)
