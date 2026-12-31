# Question 2. Smallest wide-gap value

Recursion Exam 03 · Automated

This is unofficial practice material. It is not an official Mahat examination.
It is a topic-specific recursion exam. It is not a complete 97103 paper.

| | |
| --- | --- |
| Question | 2 |
| Identifier | `recursion-exam-03-q02` |
| Difficulty | Advanced |
| Points | 20 |
| Assessment | Automated |

A positive integer is a **wide-gap number** when it has at least two digits and every pair of neighboring digits differs by 2 or more.

Examples: `13` is a wide-gap number. `135` is a wide-gap number. `12` is not a wide-gap number, because 1 and 2 differ by 1. A one-digit number is not a wide-gap number.

The functions below are given. Do not change them.

```python
def gap_from(n, prev):
    if n == 0:
        return True
    last = n % 10
    gap = last - prev
    if gap < 0:
        gap = -gap
    if gap < 2:
        return False
    return gap_from(n // 10, last)


def is_wide_gap(num):
    if num < 10:
        return False
    return gap_from(num // 10, num % 10)
```

The list function below is also given. Do not change it.

```python
def smallest_wide(values, index=0):
    if index == len(values):
        return -1
    rest = smallest_wide(values, index + 1)
    current = values[index]
    if not is_wide_gap(current):
        return rest
    if rest == -1 or current < rest:
        return current
    return rest
```

Assume `values` is a list of positive integers. The list may be empty.

## Part a — 8 points

The list is `values = [12, 135, 8, 2468, 131]`. Trace `smallest_wide(values)`. You do not need to trace `is_wide_gap`. Write the returned value.

## Part b — 6 points

What does `smallest_wide` do in general? Include the empty list and a list with no wide-gap number.

## Part c — 6 points

Give a list of four positive integers for which `smallest_wide` returns `-1`. Explain why that list works.


## Submit

Write code in `exercise.py` when the question asks for a function. Keep the given names. Remove `raise NotImplementedError` when you write a function.

Start the quiz when the question has a quiz. Leave a value as `null` until you choose.

Print and return stay different. If the question asks for a returned value, return it.

## Test

From the repository root:

```bash
python -m pytest exams/recursion-exam-03/questions/q02
```

A passing test grades the quiz answers. Pytest grades the choices.

The unfinished starter fails until you replace the placeholder in `answers.json`.

## Quiz

### a

The list is values = [12, 135, 8, 2468, 131]. What does smallest_wide(values) return?

- `A`: 12
- `B`: 135
- `C`: 131
- `D`: -1

Choose exactly one option.

### b1

What does smallest_wide return for an empty list?

- `A`: -1
- `B`: 0
- `C`: True
- `D`: None

Choose exactly one option.

### b2

What does smallest_wide do in general?

- `A`: It returns the smallest wide-gap number in the list, or -1 if the list is empty or has no wide-gap number.
- `B`: It returns the first wide-gap number.
- `C`: It returns the largest wide-gap number.
- `D`: It returns True when every number is a wide-gap number.

Choose exactly one option.

### c

Which list of four positive integers makes smallest_wide return -1?

- `A`: [12, 8, 21, 10]
- `B`: [13, 8, 21, 10]
- `C`: [135, 12, 8, 21]
- `D`: [2468, 12, 8, 10]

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
python scripts/run_quiz.py exams/recursion-exam-03/questions/q02
```

On some computers the command is `python3`.

Choose your answers in the window.

Your answers will be saved automatically in `answers.json`.

If a window cannot open, the same command uses the terminal.

Do not edit `answers.json` by hand.

## Check your answers

From the repository root:

```bash
python -m pytest exams/recursion-exam-03/questions/q02
```

---

Previous: [Question 1. Wide-gap numbers](../q01/README.md) · Next: [Question 3. Reverse a range with two indexes](../q03/README.md)
