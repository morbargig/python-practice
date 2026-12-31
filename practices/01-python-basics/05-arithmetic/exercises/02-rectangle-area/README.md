# 05 — Calculate Rectangle Area

Arithmetic Operators · Write code · Easy

| | |
| --- | --- |
| Subject | Arithmetic Operators |
| Exercise ID | `py.l01.e05` |
| Activity | Write code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Multiply two integers from input. |
| Prerequisites | py.l01.e03 |

## Task

Read the length and the width of a rectangle. Both are whole numbers and are not negative. Print the area.

## Input

Line 1 is the length. Line 2 is the width.

Call `input()` with no message inside the parentheses.

## Output

Print one integer. The area is length times width.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
4
6
```

Output:

```text
24
```
### Example 2

Input:

```text
7
1
```

Output:

```text
7
```

## Restrictions

- Use * for multiplication.
- Do not use a list or a loop.

## Edge cases

- A side can be 0. The area is then 0.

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

- Area means length times width.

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
python -m pytest practices/01-python-basics/05-arithmetic/exercises/02-rectangle-area
```

A test failure shows the input, the expected output, and the output your program printed.

The study guide is [study-guide.md](../../../study-guide.md).

---

Previous: [22 — Complete the Difference](../07-complete-difference/README.md) · Next: [06 — Convert Minutes to Seconds](../03-minutes-to-seconds/README.md)
