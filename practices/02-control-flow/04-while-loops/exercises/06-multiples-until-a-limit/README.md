# Multiples Until a Limit

Control Flow · Write code · Easy

| | |
| --- | --- |
| Subject | While Loops |
| Exercise ID | `py.m02.while.e03` |
| Activity | Write code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Stop a while loop at a limit. |
| Prerequisites | py.m02.while.c01 |

## Task

Read a factor and a limit. The factor is greater than or equal to 1. Print the multiples of the factor from the factor through the limit. If the limit is smaller than the factor, print no lines. Use `while`.

## Input

Line 1 is the factor. Line 2 is the limit.

Call `input()` with no message inside the parentheses.

## Output

Print one multiple per line, or no lines.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
3
12
```

Output:

```text
3
6
9
12
```

### Example 2

Input:

```text
4
3
```

Output:

Print no lines.

## Restrictions

- Do not use a list.
- Do not add a library.
- Use while.
- Do not use for or range().

## Edge cases

- One multiple when the factor equals the limit.
- No lines when the limit is too small.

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

- Start at the factor.
- Add the factor after each print.
- Stop when the value is greater than the limit.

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
python -m pytest practices/02-control-flow/04-while-loops/exercises/06-multiples-until-a-limit
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Complete the Condition](../05-complete-the-condition/README.md) · Next: [Fix an Infinite Loop](../07-fix-an-infinite-loop/README.md)
