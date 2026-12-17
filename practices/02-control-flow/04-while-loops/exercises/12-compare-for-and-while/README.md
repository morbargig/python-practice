# Compare For and While

| | |
| --- | --- |
| Exercise ID | `py.m02.while.w01` |
| Activity | Explain the algorithm |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Choose for or while from the kind of stop the problem uses. |
| Prerequisites | py.m02.while.e07 |

## Task

Explain one job for `for` and one job for `while`.

Use these two jobs.

1. Print the integers 1 through 5.
2. Read integers until the user enters 0.

Say which loop fits each job, and why.

Write the explanation in `answer.md`. Replace `Write your explanation here.` Pytest does not grade the words.

## Input

There is no program input.

Do not call `input()`.

## Output

Write the explanation under `Answer:` in `answer.md`.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

The program reads no input.

Output:

```text
1 through 5 has a known count
```

### Example 2

Input:

The program reads no input.

Output:

```text
Stop at 0 is a sentinel
```

## Restrictions

- Use short sentences.
- Use the words condition and sentinel.

## Edge cases

- A known count can use for.
- A sentinel can use while.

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

- Say what you know before the loop starts.
- Say what you must update in a while loop.

## Test

From the repository root:

```bash
python -m pytest practices/02-control-flow/04-while-loops/exercises/12-compare-for-and-while
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).
