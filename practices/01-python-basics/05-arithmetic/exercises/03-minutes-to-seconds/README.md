# 06 — Convert Minutes to Seconds

Arithmetic Operators · Write code · Easy

| | |
| --- | --- |
| Subject | Arithmetic Operators |
| Exercise ID | `py.l01.e06` |
| Activity | Write code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Multiply a time amount by 60. |
| Prerequisites | py.l01.e05 |

## Task

Read a number of minutes. The number is a whole number and is not negative. Print the same time in seconds.

## Input

One line. The line is the number of minutes.

Call `input()` with no message inside the parentheses.

## Output

Print one integer. It is the number of seconds.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
2
```

Output:

```text
120
```
### Example 2

Input:

```text
0
```

Output:

```text
0
```

## Restrictions

- One minute is 60 seconds.
- Do not use a loop.
- Do not import a time library.

## Edge cases

- 0 minutes is 0 seconds.
- 90 minutes is 5400 seconds.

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

- Multiply the minutes by 60.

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
python -m pytest practices/01-python-basics/05-arithmetic/exercises/03-minutes-to-seconds
```

A test failure shows the input, the expected output, and the output your program printed.

The study guide is [study-guide.md](../../../study-guide.md).

---

Previous: [05 — Calculate Rectangle Area](../02-rectangle-area/README.md) · Next: [23 — Complete One Item Cost](../08-complete-one-item/README.md)
