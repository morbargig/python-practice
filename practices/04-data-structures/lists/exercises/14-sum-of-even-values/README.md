# Sum of Even Values

Data Structures · Write code · Advanced

| | |
| --- | --- |
| Subject | Lists |
| Exercise ID | `py.m04.list.e09` |
| Activity | Write code |
| Difficulty | Advanced |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Add the even values in a list with an accumulator. |
| Prerequisites | py.m04.list.e04 |

## Task

Read N. Then read N integers. Store them in a list. Print the sum of the even values. If there is no even value, print 0.

Do this task after the index tasks and the count task.

## Input

Line 1 is N.

The next N lines are integers.

Call `input()` with no message inside the parentheses.

## Output

Print one integer: the sum of the even values.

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
```

Output:

```text
14
```

### Example 2

Input:

```text
3
1
3
5
```

Output:

```text
0
```

## Restrictions

- Store the integers in a list.
- Use an accumulator. Start it before the loop.
- Do not add a library.
- Do not use `sum()`.
- Do not use a dictionary, a set, or a tuple.

## Edge cases

- N is 0. The sum is 0.
- A negative even value is included.
- Zero is even.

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

- Start the total at 0.
- Add a value when it is even.

</details>

## Where you write

Edit `exercise.py`. Write the program inside `main()`. Leave the last lines that call `main()`.

## How to submit

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/04-data-structures/lists/exercises/14-sum-of-even-values
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

## Common mistakes

- Odd values are added.
- The total starts inside the loop.
- Zero is treated as odd.

The subject page is [README.md](../../README.md).

---

Previous: [Return a Count](../13-return-a-count/README.md) · Next: [List Report](../15-list-report/README.md)
