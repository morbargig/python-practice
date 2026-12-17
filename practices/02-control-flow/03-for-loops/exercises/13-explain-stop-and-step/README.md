# Explain Stop and Step

| | |
| --- | --- |
| Exercise ID | `py.m02.for.w01` |
| Activity | Explain the algorithm |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Explain that range stops before the stop value. |
| Prerequisites | py.m02.for.e08 |

## Task

Explain why `range(1, 4)` prints 1, 2, and 3, not 4.

Then explain what the step does in `range(2, 7, 2)`.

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
1
2
3
```

### Example 2

Input:

The program reads no input.

Output:

```text
2
4
6
```

## Restrictions

- Use short sentences.
- Use the words stop and step.

## Edge cases

- The stop value is not visited.
- The step changes the gap between values.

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

- Say where the loop starts.
- Say the first value that is not printed.

## Test

From the repository root:

```bash
python -m pytest practices/02-control-flow/03-for-loops/exercises/13-explain-stop-and-step
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).
