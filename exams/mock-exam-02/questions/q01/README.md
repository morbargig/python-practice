# Question 1. Ready garden tags

Mock Exam 02 · Section A · Automated

This is unofficial practice material. It is not an official Mahat examination.

| | |
| --- | --- |
| Question | 1 |
| Section | A |
| Points | 12 |
| Learning objectives | Analyze characters in a string. Write a helper function. Process several input lines. |
| Prerequisites | Strings, functions, loops, and input |
| Assessment | Automated |

A garden tag is **ready** when all of these rules hold:

- its length is at least 3
- the first character is a letter from `A` to `Z` or from `a` to `z`
- the last character is a digit from `0` to `9`
- the tag does not contain a space

Comparison of letters is case-sensitive only in the sense that both uppercase and lowercase letters are allowed. A digit is not a letter.

Examples:

- `"A12"` is ready.
- `"plot4"` is ready.
- `"12A"` is not ready, because it starts with a digit.
- `"B7"` is not ready, because its length is 2.
- `"A 1"` is not ready, because it contains a space.

## Part a — 8 points

Write `is_ready_tag`. Keep this signature:

```python
def is_ready_tag(text):
```

Return `True` if `text` is a ready tag. Otherwise return `False`.

## Part b — 4 points

Write `main`. Read tags, one per line, until the line `STOP`. Do not count `STOP`. Print how many of the tags that were read are ready.

## Input

`is_ready_tag` receives one string.

`main` reads zero or more tags, then `STOP`.

## Output

`is_ready_tag("plot4")` returns `True`.

For this input:

```text
A12
12A
plot4
STOP
```

`main` prints:

```text
2
```

## Restrictions

- Keep the names `is_ready_tag` and `main`.
- Do not use a dictionary.
- Do not use a set.
- Do not add a library.
- Print the count. Do not print extra words.

## Edge cases

- An empty string is not ready.
- A tag of length 2 is not ready.
- A tag that starts with a digit is not ready.
- A tag that contains a space is not ready.
- One letter then a digit is ready only when the length is at least 3.
- A last character that is not a digit is not ready.

## Steps

1. Read the problem.
2. Identify the input.
3. Identify the expected output.
4. Design the algorithm.
5. Trace the algorithm by hand.
6. Write the code.
7. Test the result.
8. Check the edge cases.
9. Explain the solution.

## Test

From the repository root:

```bash
python -m pytest exams/mock-exam-02/questions/q01
```

The Hebrew page is [README.he.md](README.he.md).

---

Previous: Start · Next: [Question 2. Positive numbers and rising pairs](../q02/README.md)
