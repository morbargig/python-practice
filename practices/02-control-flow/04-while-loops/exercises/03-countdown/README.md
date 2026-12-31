# Countdown

Control Flow · Write code · Easy

| | |
| --- | --- |
| Subject | While Loops |
| Exercise ID | `py.m02.while.e02` |
| Activity | Write code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Count down until the condition becomes false. |
| Prerequisites | py.m02.while.e01 |

## Task

Read N. Print the integers from N down to 1. If N is less than 1, print no lines. Use `while`.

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
1
```

Output:

```text
1
```

## Restrictions

- Do not use a list.
- Do not add a library.
- Use while.
- Do not use for or range().

## Edge cases

- 1 is printed.
- 0 does not enter the loop.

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

- Start at N.
- Subtract 1 on every pass.
- Stop when the value is less than 1.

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
python -m pytest practices/02-control-flow/04-while-loops/exercises/03-countdown
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Count Up](../02-count-up/README.md) · Next: [Trace the Counter](../04-trace-the-counter/README.md)
