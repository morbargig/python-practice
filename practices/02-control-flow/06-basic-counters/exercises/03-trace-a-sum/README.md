# Trace a Sum

Basic Counters and Accumulators · Trace table · Easy

| | |
| --- | --- |
| Subject | Basic Counters and Accumulators |
| Exercise ID | `py.m02.cnt.t01` |
| Activity | Trace table |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Write the accumulator after each update. |
| Prerequisites | py.m02.cnt.e01 |

## Task

Trace the sum of 1, 2, and 3. The total starts at 0.

Store every total in `total`, starting at 0. Print the final total. The check reads each stored total.

The sum of 1 and 2 looks like this:

```text
3
```

Your trace adds 3 as well.

## Input

There is no input. The values are 1, 2, and 3.

Do not call `input()`.

## Output

Print one line, the final total.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

The program reads no input.

Output:

```text
6
```

## Restrictions

- Print the final total. Do not print each update.
- Do not use sum().
- Do not use a list.

## Edge cases

- The first stored total is 0.
- The printed number is the last total.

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

- Add one value at a time.
- Do not skip the start value.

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
python -m pytest practices/02-control-flow/06-basic-counters/exercises/03-trace-a-sum
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Print with a Counter](../02-print-with-a-counter/README.md) · Next: [Complete the Start Value](../04-complete-the-start-value/README.md)
