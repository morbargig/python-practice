# Compare For and While

While Loops · Explain the algorithm · Easy

| | |
| --- | --- |
| Subject | While Loops |
| Exercise ID | `py.m02.while.w01` |
| Activity | Explain the algorithm |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Choose for or while from the kind of stop the problem uses. |
| Prerequisites | py.m02.while.e07 |

## Task

Job 1: print the integers 1 through 5. Job 2: read integers until the user enters 0.

This is a quiz. Choose answers. Do not write a program.

## Quiz

### q1

Which loop fits printing the integers 1 through 5?

- `A`: `for`, because the count is known before the loop starts
- `B`: `while`, because the program must wait for a sentinel
- `C`: Neither loop can print those integers
- `D`: `while`, because 5 is a sentinel

Choose exactly one option.

### q2

Which loop fits reading integers until the user enters 0?

- `A`: `for`, because the number of inputs is known in advance
- `B`: `while`, because the stop depends on a sentinel condition
- `C`: `for`, because 0 is the start value of range
- `D`: Neither loop can read input

Choose exactly one option.

### q3

What is the sentinel in the second job?

- `A`: 0, the value that stops the input
- `B`: 1, the first printed integer
- `C`: 5, the last printed integer
- `D`: There is no sentinel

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
1 through 5 has a known count. Stop at 0 is a sentinel.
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
python scripts/run_quiz.py practices/02-control-flow/04-while-loops/exercises/12-compare-for-and-while
```

On some computers the command is `python3`.

Choose your answers in the window.

Your answers will be saved automatically in `answers.json`.

If a window cannot open, the same command uses the terminal.

Do not edit `answers.json` by hand.

## Check your answers

From the repository root:

```bash
python -m pytest practices/02-control-flow/04-while-loops/exercises/12-compare-for-and-while
```

## Test

From the repository root:

```bash
python -m pytest practices/02-control-flow/04-while-loops/exercises/12-compare-for-and-while
```

On Windows you can also use:

```bash
python3 -m pytest practices/02-control-flow/04-while-loops/exercises/12-compare-for-and-while
```

A correct set of answers passes. A wrong answer fails. An unfinished answer fails.

This is low-stakes practice. The public tests store the expected choices so they can grade correctness. A person who reads `test_exercise.py` can see those choices. They are not hidden.

The subject page is [README.md](../../README.md).

---

Previous: [Convert a Counted Loop](../11-convert-a-counted-loop/README.md) · Next: End
