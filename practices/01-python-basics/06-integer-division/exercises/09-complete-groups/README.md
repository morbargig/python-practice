# 24 — Complete Groups and Leftover

Integer Division and Remainder · Complete the code · Intermediate

| | |
| --- | --- |
| Subject | Integer Division and Remainder |
| Exercise ID | `py.l01.c03` |
| Activity | Complete the code |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Finish a program that prints whole groups and the leftover. |
| Prerequisites | py.l01.p03. Do this before py.l01.e07. |

## Task

The total and the group size are already read in `exercise.py`. The group size is never 0. Print how many whole groups fit. Then print what is left.

## Input

Line 1 is the total. Line 2 is the group size. Both are whole numbers. The total is not negative. The group size is greater than 0.

`exercise.py` already reads those lines. Do not call `input()` again.

## Output

Print two lines, `groups` and `leftover`. Use one `print` for the name and the value. The comma between them adds one space. Do not join them with `+`.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
17
5
```

Output:

```text
groups 3
leftover 2
```
### Example 2

Input:

```text
0
5
```

Output:

```text
groups 0
leftover 0
```

## Restrictions

- Use // and %. Do not use a loop.

## Edge cases

- A total of 0 gives 0 groups and leftover 0.
- 100 and 60 give 1 group and leftover 40.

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

- The first printed line uses //. The second printed line uses %.

</details>

## How to submit

`exercise.py` already reads the input. Replace `raise NotImplementedError` with the missing lines.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/01-python-basics/06-integer-division/exercises/09-complete-groups
```

A test failure shows the input, the expected output, and the output your program printed.

The study guide is [study-guide.md](../../../study-guide.md).

---

Previous: [13 — Predict Three Divisions](../03-predict-three-divisions/README.md) · Next: [Print the Last Digit](../11-print-the-last-digit/README.md)
