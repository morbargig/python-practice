# 27 — Greeting and Next Year

Combined challenges · Combined challenge · Intermediate

| | |
| --- | --- |
| Subject | Combined challenge |
| Exercise ID | `py.l01.m01` |
| Activity | Combined challenge |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Use a string and an integer in one program. |
| Prerequisites | py.l01.e02 and py.l01.e04 |

## Task

Read a name and an age. The age is a whole number and is not negative. Print a greeting. Then print the age next year.

## Input

Line 1 is the name. Line 2 is the age.

Call `input()` with no message inside the parentheses.

## Output

Print two lines. The first line is Hello, and then the name. The second line is Next year: and then the new age. Put one space after the colon.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
Ada
17
```

Output:

```text
Hello, Ada
Next year: 18
```
### Example 2

Input:

```text
Noa
0
```

Output:

```text
Hello, Noa
Next year: 1
```

## Restrictions

- Do not convert the name to a number.
- Convert the age with int().
- Do not use a loop or a list.

## Edge cases

- A one-letter name is valid.
- Age 0. Next year is 1.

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

- This joins one idea from the name exercise and one idea from the age exercise.

</details>

## How to submit

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest challenges/27-combined-greeting-and-age
```

A test failure shows the input, the expected output, and the output your program printed.

The study guide is [study-guide.md](../../practices/01-python-basics/study-guide.md).

---

Previous: [Explain a Clear Name](../../practices/01-python-basics/01-variables/exercises/07-explain-a-clear-name/README.md) · Next: [22 — Complete the Difference](../../practices/01-python-basics/05-arithmetic/exercises/07-complete-difference/README.md)
