# List Report

Data Structures · Combined challenge · Challenge

| | |
| --- | --- |
| Subject | Lists |
| Exercise ID | `py.m04.list.m01` |
| Activity | Combined challenge |
| Difficulty | Challenge |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Join length, ends, a count, a sum of even values, and a count above the average. |
| Prerequisites | py.m04.list.e07, py.m04.list.e08, py.m04.list.e09, py.m04.list.w01 |

## Task

Join ideas from this subject.

Read N. N is at least 1. Then read N integers. Then read a target integer. Print six lines:

1. The length.
2. The first element.
3. The last element.
4. How many elements equal the target.
5. The sum of the even values.
6. How many elements are greater than the average.

The average is the sum of all values divided by N. Greater than is not greater than or equal to.

Do this task after the index tasks and the count task.

## Input

Line 1 is N. N is at least 1.

The next N lines are integers.

The next line is the target.

Call `input()` with no message inside the parentheses.

## Output

Print six lines, in the order named in the task.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
5
4
7
2
3
8
4
```

The values are 4, 7, 2, 3, and 8. The average is 4.8. The values greater than 4.8 are 7 and 8.

Output:

```text
5
4
8
1
14
2
```

### Example 2

Input:

```text
1
6
6
```

Output:

```text
1
6
6
1
6
0
```

## Restrictions

- Print the six lines in the named order.
- Store the integers in a list.
- Use counters and an accumulator.
- Do not add a library.
- Do not use `sum()`.
- Do not use a dictionary, a set, or a tuple.
- Do not sort the list.

## Edge cases

- N is 1. The first element and the last element are the same.
- No value is greater than the average. Print 0 on the last line.
- A value equal to the average is not greater than the average.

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

- Print the length first.
- The last index is `len(numbers) - 1`.
- Compute the average after you have the total of all values.

</details>

## Where you write

Edit `exercise.py`. Write the program inside `main()`. Leave the last lines that call `main()`.

## How to submit

The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/04-data-structures/lists/exercises/15-list-report
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

## Common mistakes

- The six lines are printed in a different order.
- A value equal to the average is counted.
- The last element uses `len(numbers)` as the index.

The subject page is [README.md](../../README.md).

---

Previous: [Sum of Even Values](../14-sum-of-even-values/README.md) · Next: End
