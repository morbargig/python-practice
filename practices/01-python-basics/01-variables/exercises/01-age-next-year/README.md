# Calculate Age Next Year

Python Basics · Write code · Easy

| | |
| --- | --- |
| Subject | Variables |
| Exercise ID | `py.l01.e04` |
| Activity | Write code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Read one integer and add 1. |
| Prerequisites | py.l01.e03 |

## Task

Read one age. The age is a whole number and is not negative. Store it in `age`. Print `age + 1`. The check reads `age`.

## Input

One line. The line is the age.

Call `input()` with no message inside the parentheses.

## Output

Print one integer. It is the age plus 1.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
17
```

Output:

```text
18
```
### Example 2

Input:

```text
0
```

Output:

```text
1
```

## Restrictions

- Use int().
- Do not use a list or a loop.

## Edge cases

- Age 0 is valid. Next year is 1.
- Age 64. Next year is 65.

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

- Next year means add 1.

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
python -m pytest practices/01-python-basics/01-variables/exercises/01-age-next-year
```

A test failure shows the input, the expected output, and the output your program printed.

The study guide is [study-guide.md](../../../study-guide.md).

---

Previous: [Complete Text from a Number](../../../04-type-conversion/exercises/07-complete-text-from-a-number/README.md) · Next: [Update a Stored Number](../04-update-a-stored-number/README.md)
