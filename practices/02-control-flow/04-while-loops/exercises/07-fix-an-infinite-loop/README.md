# Fix an Infinite Loop

Control Flow · Find and fix a bug · Intermediate

| | |
| --- | --- |
| Subject | While Loops |
| Exercise ID | `py.m02.while.d01` |
| Activity | Find and fix a bug |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Update the variable that the loop condition tests. |
| Prerequisites | py.m02.while.e03 |

## Task

Read N. Print the integers from N down to 1. If N is less than 1, print no lines. The program in `buggy.py` never changes `number`, so the loop does not end when N is at least 1.

Read `buggy.py`. Write the fixed program in `exercise.py`.

## Input

Line 1 is N.

Call `input()` with no message inside the parentheses.

## Output

Print one integer per line, or no lines.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
3
```

Output:

```text
3
2
1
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

## Edge cases

- The loop must end.
- 0 prints no lines.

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

- The condition uses `number`.
- Subtract 1 on every pass.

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
python -m pytest practices/02-control-flow/04-while-loops/exercises/07-fix-an-infinite-loop
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Multiples Until a Limit](../06-multiples-until-a-limit/README.md) · Next: [Read Until Zero](../08-read-until-zero/README.md)
