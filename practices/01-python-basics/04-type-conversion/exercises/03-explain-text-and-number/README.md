# 25 — Explain 83 and 11

| | |
| --- | --- |
| Exercise ID | `py.l01.w01` |
| Activity | Explain the algorithm |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Explain the difference between string join and integer addition. |
| Prerequisites | py.l01.p02 |

## Task

Explain this program in your own words.

```python
print("8" + "3")
print(int("8") + int("3"))
```

Say why the first line prints 83. Say why the second line prints 11. Use the words string, integer, and print.

Write the explanation in `answer.md`, under the line `Answer:`. This task has no program to hand in.

## Input

The program reads no input.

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
A different explanation, to show the form only:
The value 9 is an integer. The value 1 is an integer. Add gives 10. print writes 10.
```

## Restrictions

- Do not only write the two numbers.
- Name the type of each value.

## Edge cases

- The quotes are part of the reason. The quotes are not part of the printed text.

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

- Start with the first print. Then explain int().

## Your answer

Write in `answer.md` under `Answer:`. Replace the line `Write your explanation here.`

Pytest does not grade the words. It only checks that the placeholder is gone. Your instructor reads the explanation.

## Test

From the repository root:

```bash
python -m pytest practices/01-python-basics/04-type-conversion/exercises/03-explain-text-and-number
```

Pytest only checks that the placeholder is gone. Your instructor reads the words.

The study guide is [study-guide.md](../../../study-guide.md).
