# Print Each Element

Data Structures · Write code · Easy

| | |
| --- | --- |
| Subject | Lists |
| Exercise ID | `py.m04.list.e03` |
| Activity | Write code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Walk a list and print each element. |
| Prerequisites | py.m04.list.d01 |

## Task

Read N. Then read N integers. Store them in a list. Print each element on its own line, in the same order. If N is 0, print nothing.

## Input

Line 1 is N.

The next N lines are integers.

Call `input()` with no message inside the parentheses.

## Output

Print one line for each element.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
3
4
7
2
```

Output:

```text
4
7
2
```

### Example 2

Input:

```text
0
```

Output:

The program prints no lines.

## Restrictions

- Store the integers in a list.
- Walk the list with a loop.
- Do not add a library.
- Do not use a dictionary, a set, or a tuple.

## Edge cases

- N is 0. Print no lines.
- N is 1. Print that one element.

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

- A `for` loop can visit each element.
- Print inside the loop.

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
python -m pytest practices/04-data-structures/lists/exercises/07-print-each-element
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

## Common mistakes

- The whole list is printed on one line.
- The indexes are printed instead of the elements.
- An empty list still prints a line.

The subject page is [README.md](../../README.md).

---

Previous: [Fix the Last Element](../06-fix-the-last-element/README.md) · Next: [Count a Target](../08-count-a-target/README.md)
