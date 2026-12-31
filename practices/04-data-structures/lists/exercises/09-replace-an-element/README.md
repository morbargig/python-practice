# Replace an Element

Data Structures · Write code · Intermediate

| | |
| --- | --- |
| Subject | Lists |
| Exercise ID | `py.m04.list.e05` |
| Activity | Write code |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Change one element in the original list. |
| Prerequisites | py.m04.list.e03 |

## Task

Read three integers. Store them in a list. Read an index. Read a new value. Change the original list at that index. Print each element of the changed list on its own line.

The index is 0, 1, or 2. Changing the original list is not the same as creating a new list. This task changes the original list.

## Input

Line 1 is the first integer.

Line 2 is the second integer.

Line 3 is the third integer.

Line 4 is the index.

Line 5 is the new value.

Call `input()` with no message inside the parentheses.

## Output

Print three lines: the three elements after the change.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
4
7
2
1
9
```

Output:

```text
4
9
2
```

### Example 2

Input:

```text
4
7
2
0
5
```

Output:

```text
5
7
2
```

## Restrictions

- Change the original list.
- Do not create a second list for the result.
- Do not add a library.
- Do not use a dictionary, a set, or a tuple.

## Edge cases

- Index 0 changes the first element.
- Index 2 changes the last element.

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

- `numbers[index] = value` writes a new value into the same list.
- Print each element after the change.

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
python -m pytest practices/04-data-structures/lists/exercises/09-replace-an-element
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

## Common mistakes

- A new list is printed and the original list is left unchanged.
- The index is treated as a value.
- The old element is still printed.

The subject page is [README.md](../../README.md).

---

Previous: [Count a Target](../08-count-a-target/README.md) · Next: [Add and Remove the Last Element](../10-add-and-remove-the-last/README.md)
