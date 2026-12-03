# 09 — Calculate an Average

| | |
| --- | --- |
| Exercise ID | `py.l01.e09` |
| Difficulty | Challenge |
| Learning objective | Add three integers, divide by 3, and print a float with two decimal places. |
| Prerequisites | py.l01.e03 and the study guide section on float values. |

## Task

Read three integers. Each integer is on its own line. A value may be negative or zero. Print their average with two digits after the decimal point.

## Input

Three lines. Each line is one integer.

Call `input()` with no message inside the parentheses.

## Output

Print one number with two digits after the decimal point. 20 is printed as 20.00. Use this print form: print(f"{average:.2f}")

Print only the result.

## Examples

### Example 1

Input:

```text
10
20
30
```

Output:

```text
20.00
```

### Example 2

Input:

```text
1
1
2
```

Output:

```text
1.33
```

## Restrictions

- The average is the sum of the three values divided by 3.
- Use / for the division.
- Do not use sum().
- Do not use a list or a loop.
- There are always three values. Do not read a fourth line.

## Edge cases

- Three equal values, such as 1, 2, and 3. The average is 2.00.
- A negative value can appear. -3, 0, and 3 have the average 0.00.

## Steps

1. Read the task.
2. Name the input.
3. Name the output.
4. Write the steps in words before you write code.
5. Write the code inside `main`.
6. Run the examples.
7. Check the edge cases.

## Hints

- Add the three numbers first.
- Then divide by 3 with /.
- / can produce a float. A float can have a fraction.

## Starter

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
pytest practices/lesson-01/09-calculate-an-average
```

The study guide is [study-guide.md](../../../curriculum/modules/py.l01-variables-io/study-guide.md).
