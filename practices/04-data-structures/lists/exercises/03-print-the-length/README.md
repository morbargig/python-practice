# Print the Length

Data Structures · Write code · Easy

| | |
| --- | --- |
| Subject | Lists |
| Exercise ID | `py.m04.list.e02` |
| Activity | Write code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Store N integers in a list and print the length. |
| Prerequisites | py.m04.list.e01 |

## Task

Read N. Then read N integers. Store the integers in a list. Print the length of the list. If N is 0, print 0.

## Input

Line 1 is N.

The next N lines are integers.

Call `input()` with no message inside the parentheses.

## Output

Print one line: the length.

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
3
```

### Example 2

Input:

```text
0
```

Output:

```text
0
```

## Restrictions

- Store the integers in a list.
- Use `len()`.
- Do not add a library.
- Do not use a dictionary, a set, or a tuple.

## Edge cases

- N is 0. The list is empty. The length is 0.
- N is 1. The length is 1.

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

- Start with an empty list.
- Add each integer with `append`.
- `len(numbers)` is how many elements the list has.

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
python -m pytest practices/04-data-structures/lists/exercises/03-print-the-length
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

## Common mistakes

- N is printed without storing the values.
- The last index is printed instead of the length.
- An empty list is treated as missing.

The subject page is [README.md](../../README.md).

---

Previous: [Print the First Element](../02-print-the-first-element/README.md) · Next: [Trace a Walk Through a List](../04-trace-a-walk/README.md)
