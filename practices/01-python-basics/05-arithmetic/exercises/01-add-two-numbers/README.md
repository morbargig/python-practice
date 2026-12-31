# 03 — Add Two Numbers

Arithmetic Operators · Write code · Easy

| | |
| --- | --- |
| Subject | Arithmetic Operators |
| Exercise ID | `py.l01.e03` |
| Activity | Write code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Convert input to integers and add the values. |
| Prerequisites | py.l01.e02 |

## Task

Read two integers. Each integer is on its own line. Print their sum.

## Input

Line 1 is the first integer. Line 2 is the second integer. A value may be negative or zero.

Call `input()` with no message inside the parentheses.

## Output

Print the sum as one integer.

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
-2
5
```

Output:

```text
3
```

## Restrictions

- Use int() on each line from input().
- Do not use a list.
- Do not use a loop.
- Do not use sum().

## Edge cases

- 0 and 0. The sum is 0.
- -4 and -6. The sum is -10.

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

- input() gives you a string. int() turns that string into an integer.
- The string "8" plus the string "3" is "83". The integer 8 plus the integer 3 is 11.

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
python -m pytest practices/01-python-basics/05-arithmetic/exercises/01-add-two-numbers
```

A test failure shows the input, the expected output, and the output your program printed.

The study guide is [study-guide.md](../../../study-guide.md).

---

Previous: [Fix an Input Prompt](../../../03-input-and-output/exercises/07-fix-an-input-prompt/README.md) · Next: [12 — Predict Text and a Number](../../../04-type-conversion/exercises/01-predict-text-and-number/README.md)
