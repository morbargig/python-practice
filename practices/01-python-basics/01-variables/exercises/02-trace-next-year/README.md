# 16 — Trace Age Next Year

Python Basics · Trace table · Beginner

| | |
| --- | --- |
| Subject | Variables |
| Exercise ID | `py.l01.t01` |
| Activity | Trace table |
| Difficulty | Beginner |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Write each name and each value for a one-step calculation. |
| Prerequisites | py.l01.e04 |

## What you are learning

A variable is a name that keeps a value. This exercise asks you to trace one calculation. You store a value, store a new value that uses it, and print the new value.

You write the program. The test checks the printed line and the stored names. Your instructor can still ask you to explain the trace.

## Task

Trace this algorithm by hand for age 17.

1. Store 17 in `age`.
2. Store `age + 1` in `next_age`.
3. Print `next_age`.

The form below uses age 4. Your program uses 17. Store the age in `age` and the next age in `next_age`. Print only `next_age`.

```python
age = 4
next_age = age + 1
print(next_age)
```

That program prints `5`. The check reads `age` and `next_age`. You do not call `locals()`.

## Input

There is no input. The age is 17.

Do not call `input()`.

## Output

Print one integer, the next age.

Print only the result. Do not return it.

## Examples

No sample output is given for this task. Compute the output by hand. The task shows the program or the line labels.

## Restrictions

- Use the names `age` and `next_age`.
- Print only the next age.

## Edge cases

- The printed value and `next_age` are the same number in this trace.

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

- Write one line each time a variable gets a value.

</details>

## Where you write

Open `exercise.py` in this folder. You may edit only the lines inside `main()`, between these two comments:

```text
# STUDENT CODE — START
# STUDENT CODE — END
```

Leave the other lines as they are. The comments show the edit region. They are a study aid. They are not a security boundary.

Remove `raise NotImplementedError` and write your lines in its place.

## How to submit

The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

On Windows, macOS, and Linux, use the Python you installed for this course. In Google Colab, paste the file into a notebook cell and call `main()`. Edit the same region.

## Test

From the repository root:

```bash
python -m pytest practices/01-python-basics/01-variables/exercises/02-trace-next-year
```

The public test checks the printed line, then the names `age` and `next_age` in that order.

A second test checks that the two comment lines and the call to `main()` are still in the file. That test is a study aid. It is not a security boundary.

While the starter is unfinished, the failure looks like this:

```text
Checked: the printed line, then the names age and next_age in order
Result: failed.

The exercise is not finished. Write your program inside main().

Hint: Use the names age and next_age. Print only next_age.
Review: A variable is a name that keeps a value. Read the Variables page, then trace age and next_age by hand.
```

After you write the program, a wrong result shows an Expected block and a Got block. Compare those two blocks. The hint does not tell you the cause.

A passing test checks this trace. That status is PASS. The reflection below is for your instructor.

## Common mistakes

- `raise NotImplementedError` is still inside `main()`.
- The printed line shows the first stored value.
- A name in the program is not a name in the task.

## Reflection

Pytest does not read these answers. Write them for your instructor.

1. What value is stored in `age` before `next_age` is stored?
2. Why is the printed number different from the first stored value?

Read [Variables](../../README.md) before you try again. The module study guide is [study-guide.md](../../../study-guide.md).

---

Previous: [Keep Two Values](../05-keep-two-values/README.md) · Next: [Trace an Update](../06-trace-an-update/README.md)
