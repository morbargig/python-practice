# Question 1. Stable shelf labels

Mock Exam 01 · Section A · Automated

This is unofficial practice material. It is not an official Mahat examination.

| | |
| --- | --- |
| Question | 1 |
| Section | A |
| Points | 12 |
| Activity | Exam practice |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objectives | Analyze characters in a string. Write a helper function. Process several input lines. |
| Prerequisites | Strings, functions, loops, and input |
| Assessment | Automated |

> [!NOTE]
> This page is unofficial practice. It is not an official Mahat examination.

## Task

A shelf label is **stable** when it is not empty and no character appears more than twice. Comparison is case-sensitive. `'A'` and `'a'` are different characters.

Examples:

- `"A1A1"` is stable.
- `"book"` is stable.
- `"aaa"` is not stable, because `'a'` appears three times.
- `"Aa"` is stable.

## Part a — 8 points

Write `is_stable_label`. Keep this signature:

```python
def is_stable_label(text):
```

Return `True` if `text` is a stable label. Otherwise return `False`.

## Part b — 4 points

Write `main`. Read labels, one per line, until the line `END`. Do not count `END`. Print how many of the labels that were read are stable.

## Input

`is_stable_label` receives one string.

`main` reads zero or more labels, then `END`.

## Output

`is_stable_label("book")` returns `True`.

For this input:

```text
book
aaa
Aa
END
```

`main` prints:

```text
2
```

## Restrictions

- Keep the names `is_stable_label` and `main`.
- Do not use a dictionary.
- Do not use a set.
- Do not add a library.
- Print the count. Do not print extra words.

## Edge cases

- An empty string is not stable.
- A string with one character is stable.
- Two equal characters are allowed.
- Three equal characters are not allowed.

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

## How to submit

Write code in `exercise.py`. Keep the given names. Remove `raise NotImplementedError` when you write a function.

Print and return stay different. If the question asks for a returned value, return it.

## Test

From the repository root:

```bash
python -m pytest exams/mock-exam-01/questions/q01
```

The Hebrew page is [README.he.md](README.he.md).

---

Previous: Start of Mock Exam 01 · Next: [Even numbers and adjacent pairs](../q02/README.md)
