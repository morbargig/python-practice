# Read Until Valid

Control Flow · Write code · Intermediate

| | |
| --- | --- |
| Subject | While Loops |
| Exercise ID | `py.m02.while.e05` |
| Activity | Write code |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Repeat input until a value is inside a range. |
| Prerequisites | py.m02.while.e04 |

## Task

Read integers until you read a value from 1 through 10, including 1 and 10. Print that value. Do not print the invalid values.

## Input

One integer per line. One of them is from 1 through 10.

Call `input()` with no message inside the parentheses.

## Output

Print the first valid integer.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
0
11
5
```

Output:

```text
5
```

### Example 2

Input:

```text
7
```

Output:

```text
7
```

## Restrictions

- Do not use a list.
- Do not add a library.
- Use while.
- Do not use for or range().

## Edge cases

- 1 and 10 are valid.
- 0 and 11 are not valid.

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

- Keep reading while the value is outside the range.
- Then print the value that ended the loop.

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
python -m pytest practices/02-control-flow/04-while-loops/exercises/09-read-until-valid
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Read Until Zero](../08-read-until-zero/README.md) · Next: [Repeat Until the Target](../10-repeat-until-target/README.md)
