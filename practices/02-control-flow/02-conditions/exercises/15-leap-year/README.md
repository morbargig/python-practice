# Leap Year

Control Flow · Write code · Advanced

| | |
| --- | --- |
| Subject | Conditions |
| Exercise ID | `py.m02.cond.e10` |
| Activity | Write code |
| Difficulty | Advanced |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Order divisible-by tests so the special cases win. |
| Prerequisites | py.m02.cond.w01 |

## Task

Read one year. Print `Yes` or `No`.

- If the year is divisible by 400, print `Yes`.
- Otherwise, if it is divisible by 100, print `No`.
- Otherwise, if it is divisible by 4, print `Yes`.
- Otherwise print `No`.

Test 400 before 100, and 100 before 4.

## Input

Line 1 is a year.

Call `input()` with no message inside the parentheses.

## Output

Print `Yes` or `No`.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
2000
```

Output:

```text
Yes
```

### Example 2

Input:

```text
1900
```

Output:

```text
No
```

## Restrictions

- Do not use a list.
- Do not add a library.
- Use `%`.
- Do not use a loop.

## Edge cases

- 1900 is divisible by 4 and by 100, but not by 400.
- 2000 is divisible by 400.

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

- The first matching rule wins.
- A century year is a leap year only when 400 divides it.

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
python -m pytest practices/02-control-flow/02-conditions/exercises/15-leap-year
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Explain One Label](../14-explain-one-label/README.md) · Next: [Shopping Discount](../16-shopping-discount/README.md)
