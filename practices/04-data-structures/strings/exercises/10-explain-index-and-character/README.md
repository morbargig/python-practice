# Explain Index and Character

| | |
| --- | --- |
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

Then explain what `word[0]` is, and what `0` is.

Write the explanation in `answer.md`. Replace `Write your explanation here.` Pytest does not grade the words.

Hebrew: הסבירו למה אינדקס אינו תו.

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

`print(word[0])` writes:

```text
c
```

## Restrictions

- Use short sentences.
- Use the words index and character.
- Say what each printed line shows.

## Edge cases

- The first index is `0`.
- The first character of `"code"` is `"c"`.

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
- A character is the value at that position.

## Where you write

Edit `answer.md`. Keep the line `Answer:`. Replace the placeholder sentence.

## Test

From the repository root:

```bash
python -m pytest practices/04-data-structures/strings/exercises/10-explain-index-and-character
```

Pytest only checks that the placeholder is gone. Your instructor reads the words.

## Common mistakes

- The placeholder is still in `answer.md`.
- The explanation says the index and the character are the same.

The subject page is [README.md](../../README.md).
