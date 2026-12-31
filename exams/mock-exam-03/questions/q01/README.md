# Question 1. Open parcel codes

Mock Exam 03 · Section A · Automated

This is unofficial practice material. It is not an official Mahat examination.

| | |
| --- | --- |
| Question | 1 |
| Section | A |
| Points | 12 |
| Learning objectives | Analyze characters in a string. Write a helper function. Process several input lines until a sentinel. |
| Prerequisites | Strings, functions, loops, and input |
| Assessment | Automated |

A parcel code is **open** when all of these rules hold:

- its length is at least 3
- the first character is a letter from `A` to `Z`
- the last character is a letter from `A` to `Z`
- every middle character is a digit from `0` to `9`

A lowercase letter is not allowed. A space is not allowed.

Examples:

- `"A12B"` is open.
- `"Z9Y"` is open.
- `"a12B"` is not open, because it starts with a lowercase letter.
- `"A1B2"` is not open, because a middle character is a letter.
- `"AB"` is not open, because its length is 2.

## Part a — 8 points

Write `is_open_code`. Keep this signature:

```python
def is_open_code(text):
```

Return `True` if `text` is an open parcel code. Otherwise return `False`.

## Part b — 4 points

Write `main`. Read codes, one per line, until the line `END`. Do not count `END`. Print how many of the codes that were read are open.

## Input

`is_open_code` receives one string.

`main` reads zero or more codes, then `END`.

## Output

`is_open_code` returns `True` or `False`. `main` prints one integer.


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
python -m pytest exams/mock-exam-03/questions/q01
```

The Hebrew page is [README.he.md](README.he.md).

---

Previous: Start · Next: [Question 2. Even digit sums](../q02/README.md)
