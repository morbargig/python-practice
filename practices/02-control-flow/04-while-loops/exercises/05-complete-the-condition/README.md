# Complete the Condition

| | |
| --- | --- |
| Exercise ID | `py.m02.while.c01` |
| Activity | Complete the code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Write the condition that stops a counted while loop. |
| Prerequisites | py.m02.while.t01 |

## Task

Read N. Print 1 through N with `while`. If N is less than 1, print no lines.

```python
limit = int(input())
number = 1
while ________:
    print(number)
    number = number + 1
```

Write the condition. Also write the print and the update. The starter stores `number` and then stops.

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
1
2
3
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

- The condition is false immediately when N is 0.
- N is included.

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

- Compare `number` with N.
- Update `number` inside the loop or it never ends.

## Starter

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
pytest practices/02-control-flow/04-while-loops/exercises/05-complete-the-condition
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).
