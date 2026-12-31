# Fix the Last Element

Data Structures · Find and fix a bug · Intermediate

| | |
| --- | --- |
| Subject | Lists |
| Exercise ID | `py.m04.list.d01` |
| Activity | Find and fix a bug |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Read the last element with the last index. |
| Prerequisites | py.m04.list.c01 |

## Task

Read `buggy.py`. The program should print the last element of a list with three integers. It stops with an error.

Write the fixed program in `exercise.py`.

## Input

Line 1 is the first integer.

Line 2 is the second integer.

Line 3 is the third integer.

Call `input()` with no message inside the parentheses.

## Output

Print one line: the last element.

## Examples

### Example 1

Input:

```text
4
7
2
```

Output:

```text
2
```

### Example 2

Input:

```text
8
1
6
```

Output:

```text
6
```

## Restrictions

- Print the last element.
- Do not add a library.
- Do not use a negative index in this exercise.
- Do not use a dictionary, a set, or a tuple.

## Edge cases

- Three equal values print that value.
- `len(numbers)` is not an index in `numbers`.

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

- Read the index used in `buggy.py`.
- The last index is one less than the length.

</details>

## Where you write

Edit `exercise.py`. Write the fixed program inside `main()`. Leave `buggy.py` as the broken example.

## How to submit

The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/04-data-structures/lists/exercises/06-fix-the-last-element
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

## Common mistakes

- The length is still used as the index.
- The first element is printed.
- The whole list is printed.

The subject page is [README.md](../../README.md).

---

Previous: [Complete the Last Index](../05-complete-the-last-index/README.md) · Next: [Print Each Element](../07-print-each-element/README.md)
