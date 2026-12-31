# Question 10. Step numbers by recursion

Mock Exam 02 · Section C · Automated and automated

This is unofficial practice material. It is not an official Mahat examination.

| | |
| --- | --- |
| Question | 10 |
| Section | C |
| Points | 17 |
| Learning objectives | Trace recursive number analysis. Trace recursive list processing. Write a recursive function. |
| Prerequisites | Recursion, integer division, and lists |
| Assessment | Automated and automated |

A positive integer is a **step number** when it has at least two digits and each pair of neighboring digits differs by exactly 1.

The functions below are given. Do not change them.

```python
def digit_step(num, prev):
    if num == 0:
        return True
    last = num % 10
    gap = last - prev
    if gap != 1 and gap != -1:
        return False
    return digit_step(num // 10, last)


def is_step(num):
    if num < 10:
        return False
    return digit_step(num // 10, num % 10)


def first_step(values, index=0):
    if index == len(values):
        return -1
    if is_step(values[index]):
        return values[index]
    return first_step(values, index + 1)
```

## Part a — 6 points

1. Trace `is_step(2321)` and write the returned value.
2. Write the returned value of `is_step(2324)`.
3. What does `is_step(num)` do in general? Refer to the different cases of `num`.

## Part b — 6 points

The list is `values = [14, 45, 23, 8]`.

1. Trace `first_step(values)` and write the returned value. You do not need to trace `is_step`.
2. What does `first_step` do in general?

## Part c — 5 points

Write `all_step`. Keep this signature:

```python
def all_step(values):
```

Return `True` if every number in `values` is a step number. Otherwise return `False`. An empty list returns `True`. Use recursion. Do not use a loop in `all_step`. You may write two functions that work together. You may call `is_step`.

Choose the quiz answers for parts a and b in `answers.json`. Leave a value as `null` until you choose.

## Steps

1. Read the problem.
2. Identify the input.
3. Identify the expected output.
4. Design the algorithm.
5. Trace the algorithm by hand.
6. Write the code.
7. Test the result.
8. Check the edge cases.
9. Explain the solution.

## Test

From the repository root:

```bash
python -m pytest exams/mock-exam-02/questions/q10
```

The Hebrew page is [README.he.md](README.he.md).

## Quiz

### a1

What is the returned value of the first traced call named in part a?

- `A`: True
- `B`: False
- `C`: 2321
- `D`: -1

Choose exactly one option.

### a2

What is the returned value of the second traced call named in part a?

- `A`: True
- `B`: False
- `C`: 2324
- `D`: 1

Choose exactly one option.

### a3

What does is_step(num) do in general?

- `A`: It returns False for a one-digit number, and otherwise returns True only when each pair of neighboring digits differs by exactly 1.
- `B`: It returns True for every positive integer.
- `C`: It returns True when every digit is even.
- `D`: It returns the first digit.

Choose exactly one option.

### b1

For the list named in part b, what does first_step return?

- `A`: 14
- `B`: 45
- `C`: 23
- `D`: -1

Choose exactly one option.

### b2

What does first_step do in general?

- `A`: It returns the first step number in the list, or -1 if none is a step number.
- `B`: It returns the last step number.
- `C`: It returns True when every number is a step number.
- `D`: It returns how many step numbers the list has.

Choose exactly one option.

## How to answer the quiz

1. Read the supplied Python code.
2. Study each question.
3. Choose the correct answer.
4. Start the quiz and choose the answers in the window.
5. Run the test.
6. Review the feedback.
7. Retry when an answer is incorrect.

Leave a value as `null` until you choose. Use option ids such as `"A"` or `"T"`. A multiple-select answer is a list, such as `["A", "B"]`.

This is unofficial practice. The public tests store the expected choices so they can grade correctness. Those choices are not hidden.

## Start the quiz

From the repository root:

```bash
python scripts/run_quiz.py exams/mock-exam-02/questions/q10
```

On some computers the command is `python3`.

Choose your answers in the window.

Your answers will be saved automatically in `answers.json`.

If a window cannot open, the same command uses the terminal.

Do not edit `answers.json` by hand.

## Check your answers

From the repository root:

```bash
python -m pytest exams/mock-exam-02/questions/q10
```

---

Previous: [Question 9. Ferry cabins](../q09/README.md) · Next: End
