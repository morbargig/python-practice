# Add and Remove the Last Element

Data Structures · Write code · Intermediate

| | |
| --- | --- |
| Subject | Lists |
| Exercise ID | `py.m04.list.e06` |
| Activity | Write code |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Add one element, then remove the last element. |
| Prerequisites | py.m04.list.e05 |

## Task

Read three integers. Store them in a list. Read one more integer. Add that integer at the end of the list. Print each element. Then remove the last element. Print each remaining element.

Print a line `after add` before the first walk. Print a line `after remove` before the second walk.

## Input

Line 1 is the first integer.

Line 2 is the second integer.

Line 3 is the third integer.

Line 4 is the integer to add.

Call `input()` with no message inside the parentheses.

## Output

Print `after add`, then four elements, then `after remove`, then three elements.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
4
7
2
9
```

Output:

```text
after add
4
7
2
9
after remove
4
7
2
```

### Example 2

Input:

```text
1
1
1
1
```

Output:

```text
after add
1
1
1
1
after remove
1
1
1
```

## Restrictions

- Change the original list.
- Use `append` to add the new integer.
- Use `pop` to remove the last element.
- Do not add a library.
- Do not use a dictionary, a set, or a tuple.

## Edge cases

- The added value can equal a value already in the list.
- After `pop`, the list has three elements again.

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

- `append` adds one element at the end.
- `pop()` removes the last element.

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
python -m pytest practices/04-data-structures/lists/exercises/10-add-and-remove-the-last
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

## Common mistakes

- The labels are missing.
- `pop` is called before the first walk.
- A new list is built and the original list is left unchanged.

The subject page is [README.md](../../README.md).

---

Previous: [Replace an Element](../09-replace-an-element/README.md) · Next: [Explain Value and Index](../11-explain-value-and-index/README.md)
