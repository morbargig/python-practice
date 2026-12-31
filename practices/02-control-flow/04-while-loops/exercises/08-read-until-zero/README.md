# Read Until Zero

Control Flow · Write code · Intermediate

| | |
| --- | --- |
| Subject | While Loops |
| Exercise ID | `py.m02.while.e04` |
| Activity | Write code |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Stop reading at a sentinel value. |
| Prerequisites | py.m02.while.d01 |

## Task

Read integers until you read 0. Print each integer except 0. The value 0 ends the loop and is not printed. If the first value is 0, print no lines.

## Input

One integer per line. The last integer is 0.

Call `input()` with no message inside the parentheses.

## Output

Print the integers before 0, one per line, or no lines.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
4
-1
0
```

Output:

```text
4
-1
```

### Example 2

Input:

```text
0
```

Output:

Print no lines.

## Restrictions

- Do not use a list.
- Do not add a library.
- Use while.
- Do not use for or range().
- Stop when the integer is 0.

## Edge cases

- 0 is a sentinel. It is not printed.
- A value after 0 is not read as output.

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

- Read a new integer on every pass.
- Test it before you print it.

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
python -m pytest practices/02-control-flow/04-while-loops/exercises/08-read-until-zero
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Fix an Infinite Loop](../07-fix-an-infinite-loop/README.md) · Next: [Read Until Valid](../09-read-until-valid/README.md)
