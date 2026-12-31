# 19 — Fix a Joined Sum

Type Conversion · Find and fix a bug · Easy

| | |
| --- | --- |
| Subject | Type Conversion |
| Exercise ID | `py.l01.d01` |
| Activity | Find and fix a bug |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Find a missing int() conversion. |
| Prerequisites | py.l01.e03 |

## Task

This program should read two integers and print their sum. It prints the wrong result. The same program is in `buggy.py`.

```python
first = input()
second = input()
print(first + second)
```

For input `8` and `3`, this prints `83`. Write a fixed program in `exercise.py`.

## Input

Two lines. Each line is one integer. A value may be negative or zero.

Call `input()` with no message inside the parentheses.

## Output

Print the numeric sum.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
8
3
```

Output:

```text
11
```
### Example 2

Input:

```text
4
7
```

Output:

```text
11
```

## Restrictions

- Fix the types. Do not use a list or a loop.

## Edge cases

- 0 and 0. The sum is 0.
- -2 and 2. The sum is 0.

## Steps

1. Read the problem.
2. Identify the input.
3. Identify the expected output.
4. Design the algorithm. An algorithm is the steps that turn the input into the output.
5. Trace the algorithm by hand.
6. Write the code.
7. Test the result.
8. Check the edge cases.
9. Explain the solution in your own words.

## Hints

<details>
<summary>Show a hint</summary>

- input() gives a string. The bug joins text.

</details>

## Buggy program

Read `buggy.py`. You can run it from this folder:

```bash
python buggy.py
```

Write the fixed program in `exercise.py`. The unfinished `main` raises `NotImplementedError`.

## Test

From the repository root:

```bash
python -m pytest practices/01-python-basics/04-type-conversion/exercises/02-debug-joined-text
```

A test failure shows the input, the expected output, and the output your program printed.

The study guide is [study-guide.md](../../../study-guide.md).

---

Previous: [25 — Explain 83 and 11](../03-explain-text-and-number/README.md) · Next: [Read a Decimal](../04-read-a-decimal/README.md)
