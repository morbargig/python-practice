# Trace a Maximum

Basic Counters and Accumulators · Trace table · Intermediate

| | |
| --- | --- |
| Subject | Basic Counters and Accumulators |
| Exercise ID | `py.m02.cnt.t02` |
| Activity | Trace table |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Start the maximum at the first value, not at zero. |
| Prerequisites | py.m02.cnt.e09 |

## Task

The values are -4, then -1, then -7. The largest starts as the first value.

Store the largest value in `largest`. Start with the first value. Replace it only when a later value is larger. Print `largest`. The check reads each value stored in `largest`. A smaller value must not be stored.

A single value, -5, looks like this:

```text
-5
```

Do not start at 0. Zero is not one of the values.

## Input

There is no input. The values are -4, -1, and -7.

Do not call `input()`.

## Output

Print one line, the largest value.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

The program reads no input.

Output:

```text
-1
```

## Restrictions

- Start from the first value.
- Do not use max().
- Do not use a list.

## Edge cases

- -1 replaces -4.
- -7 does not replace -1.
- 0 is never stored.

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

- Compare each new value with the stored largest.
- A smaller value leaves the stored value as it was.

</details>

## How to submit

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/02-control-flow/06-basic-counters/exercises/13-trace-a-maximum
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Average of N Values](../12-average-of-n-values/README.md) · Next: [Fix the Maximum Start](../14-fix-the-maximum-start/README.md)
