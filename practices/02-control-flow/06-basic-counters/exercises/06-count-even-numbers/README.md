# Count Even Numbers

Basic Counters and Accumulators · Write code · Easy

| | |
| --- | --- |
| Subject | Basic Counters and Accumulators |
| Exercise ID | `py.m02.cnt.e03` |
| Activity | Write code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Count values that match a condition. |
| Prerequisites | py.m02.cnt.e02 |

## Task

Read N. Count how many integers from 1 through N are even. Print the count. If N is less than 1, print 0.

## Input

Line 1 is N.

Call `input()` with no message inside the parentheses.

## Output

Print one integer.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
7
```

Output:

```text
3
```

### Example 2

Input:

```text
1
```

Output:

```text
0
```

## Restrictions

- Do not use a list.
- Do not add a library.
- Do not use sum(), min(), or max().
- Do not use math.

## Edge cases

- 1 has no even integer.
- 8 has four even integers.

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
- Add 1 only when the remainder is 0.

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
python -m pytest practices/02-control-flow/06-basic-counters/exercises/06-count-even-numbers
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Sum from 1 to N](../05-sum-from-1-to-n/README.md) · Next: [Count Divisible Values](../07-count-divisible-values/README.md)
