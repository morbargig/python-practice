# 09 — Calculate an Average

Arithmetic Operators · Write code · Intermediate

| | |
| --- | --- |
| Subject | Arithmetic Operators |
| Exercise ID | `py.l01.e09` |
| Activity | Write code |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Add three integers, divide by 3, and print a float with two decimal places. |
| Prerequisites | py.l01.e03 and the study guide section on the average. |

## Task

Read three integers. Each integer is on its own line. A value may be negative or zero. Print their average with two digits after the decimal point.

## Input

Three lines. Each line is one integer.

Call `input()` with no message inside the parentheses.

## Output

Print one number with two digits after the decimal point. 20 is printed as 20.00. Use this print form: print(f"{average:.2f}")

Print only the result. Do not return it.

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

- The values 1, 2, and 3. The average is 2.00.
- Three equal values, such as 5, 5, and 5. The average is 5.00.
- Three negative values, such as -1, -1, and -1. The average is -1.00.
- -3, 0, and 3. The average is 0.00.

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

- Add the three numbers first.
- Then divide by 3 with /.
- / gives a float. A float can have a fraction.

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
python -m pytest practices/01-python-basics/05-arithmetic/exercises/05-calculate-an-average
```

A test failure shows the input, the expected output, and the output your program printed.

The study guide is [study-guide.md](../../../study-guide.md).

---

Previous: [21 — Fix the Time Split](../../../06-integer-division/exercises/08-debug-hours/README.md) · Next: [15 — Predict the Coin Lines](../../../06-integer-division/exercises/05-predict-change/README.md)
