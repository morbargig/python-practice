# 26 — Explain the Largest Coin

| | |
| --- | --- |
| Exercise ID | `py.l01.w02` |
| Activity | Explain the algorithm |
| Difficulty | Advanced |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Explain why the largest coin comes first. |
| Prerequisites | The study guide coin diagram. |

## Task

The change is 16. The rule is: use as many coins of 10 as possible, then as many coins of 5 as possible, then coins of 1.

Explain why you do not start with coins of 5. State the coin counts for the rule. Then state the coin counts if coins of 5 come first.

Write the explanation in `answer.md`, under the line `Answer:`. Do not write a program.

## Input

There is no input. The change is 16.

Do not call `input()`.

## Output

A short written explanation. Pytest does not grade the words.

Do not return a value. This activity has no program.

## Examples

### Example 1

Input:

```text
(no input)
```

Output:

```text
Name the rule. Then give the counts for that rule. Then give the counts for the other order.
```

## Restrictions

- Use the change 16, not the worked example of 43.

## Edge cases

- 16 is greater than 10 and is not a multiple of 5.

## Steps

1. Read the problem.
2. Identify the input.
3. Identify the expected output.
4. Design the algorithm. An algorithm is the steps that turn the input into the output.
5. Trace the algorithm by hand.
6. Write the explanation under Answer: in `answer.md`.
7. Read the explanation again.
8. Check the edge cases named in the task.
9. Explain the solution in your own words.

## Hints

- Compute both orders by hand before you write.

## Your answer

Write in `answer.md` under `Answer:`. Replace the line `Write your explanation here.`

Pytest does not grade the words. It only checks that the placeholder is gone. Your instructor reads the explanation.

## Test

From the repository root:

```bash
pytest practices/lesson-01/26-explain-largest-coin
```

A test failure shows the input, the expected output, and the output your program printed.

The study guide is [study-guide.md](../../../curriculum/modules/py.l01-variables-io/study-guide.md).
