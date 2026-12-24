# Explain Value and Index

| | |
| --- | --- |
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

Then explain what `numbers[0]` is, and what `0` is.

Write the explanation in `answer.md`. Replace `Write your explanation here.` Pytest does not grade the words.

Hebrew: הסבירו למה ערך אינו אינדקס.

## Input

There is no program input.

Do not call `input()`.

## Output

Write the explanation under `Answer:` in `answer.md`.

## Examples

### Example 1

`print(0)` writes:

```text
0
```

### Example 2

`print(numbers[0])` writes:

```text
4
```

## Restrictions

- Use short sentences.
- Use the words index and element.
- Say what each printed line shows.

## Edge cases

- The first index is `0`.
- The first element of `[4, 7, 2]` is `4`.

## Steps

1. Read the problem.
2. Identify the input.
3. Identify the expected output.
4. Design the algorithm.
5. Trace the algorithm by hand.
6. Write the explanation under Answer:.
7. Read the explanation again.
8. Check the edge cases named in the task.
9. Explain the solution in your own words.

## Hints

- An index is a position number.
- An element is the value at that position.

## Where you write

Edit `answer.md`. Keep the line `Answer:`. Replace the placeholder sentence.

## Test

From the repository root:

```bash
python -m pytest practices/04-data-structures/lists/exercises/11-explain-value-and-index
```

Pytest only checks that the placeholder is gone. Your instructor reads the words.

## Common mistakes

- The placeholder is still in `answer.md`.
- The explanation says the index and the element are the same.

The subject page is [README.md](../../README.md).
