# Convert a Counted Loop

Control Flow · Write code · Advanced

| | |
| --- | --- |
| Subject | While Loops |
| Exercise ID | `py.m02.while.e07` |
| Activity | Write code |
| Difficulty | Advanced |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Write a for-loop pattern with while. |
| Prerequisites | py.m02.while.e06 |

## Task

Read N. Print the same lines as this loop.

```python
for number in range(1, N + 1, 2):
    print(number)
```

Write it with `while`. If N is less than 1, print no lines.

## Input

Line 1 is N.

Call `input()` with no message inside the parentheses.

## Output

Print one odd integer per line, or no lines.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
7
```

Output:

```text
1
3
5
7
```

### Example 2

Input:

```text
2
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

- The step is 2.
- An even N is not printed.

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

- Start at 1.
- Add 2 after each print.
- Stop when the value is greater than N.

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
python -m pytest practices/02-control-flow/04-while-loops/exercises/11-convert-a-counted-loop
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Repeat Until the Target](../10-repeat-until-target/README.md) · Next: [Compare For and While](../12-compare-for-and-while/README.md)
