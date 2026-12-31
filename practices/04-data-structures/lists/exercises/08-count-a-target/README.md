# Count a Target

Data Structures · Write code · Intermediate

| | |
| --- | --- |
| Subject | Lists |
| Exercise ID | `py.m04.list.e04` |
| Activity | Write code |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Count how many elements equal a target. |
| Prerequisites | py.m04.list.e03 |

## Task

Read N. Then read N integers. Then read a target integer. Print how many elements equal the target. If none equal the target, print 0.

## Input

Line 1 is N.

The next N lines are integers.

The next line is the target.

Call `input()` with no message inside the parentheses.

## Output

Print one integer: the count.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
5
4
7
4
2
4
4
```

Output:

```text
3
```

### Example 2

Input:

```text
3
1
2
3
9
```

Output:

```text
0
```

## Restrictions

- Store the integers in a list.
- Use a counter. Start the counter before the loop.
- Do not add a library.
- Do not use a dictionary, a set, or a tuple.
- Do this count task before a sum of even values.

## Edge cases

- N is 0. The count is 0.
- Every element equals the target.
- No element equals the target.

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

- Start the counter at 0.
- Add 1 when an element equals the target.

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
python -m pytest practices/04-data-structures/lists/exercises/08-count-a-target
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

## Common mistakes

- The counter starts inside the loop.
- The target is counted as an extra value.
- A missing target prints nothing instead of 0.

The subject page is [README.md](../../README.md).

---

Previous: [Print Each Element](../07-print-each-element/README.md) · Next: [Replace an Element](../09-replace-an-element/README.md)
