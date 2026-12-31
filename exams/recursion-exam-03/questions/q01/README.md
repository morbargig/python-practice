# Question 1. Wide-gap numbers

Recursion Exam 03 · Automated

This is unofficial practice material. It is not an official Mahat examination.
It is a topic-specific recursion exam. It is not a complete 97103 paper.

| | |
| --- | --- |
| Question | 1 |
| Identifier | `recursion-exam-03-q01` |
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

## Part a — 8 points

Trace `is_wide_gap(135)`. Write each call of `gap_from`. Then write the returned value.

## Part b — 4 points

Write the returned value of `is_wide_gap(131)` and of `is_wide_gap(12)`.

## Part c — 8 points

What does `is_wide_gap(num)` do in general? Refer to a one-digit number and to a number with two or more digits.


## Submit

Write code in `exercise.py` when the question asks for a function. Keep the given names. Remove `raise NotImplementedError` when you write a function.

Start the quiz when the question has a quiz. Leave a value as `null` until you choose.

Print and return stay different. If the question asks for a returned value, return it.

## Test

From the repository root:

```bash
python -m pytest exams/recursion-exam-03/questions/q01
```

A passing test grades the quiz answers. Pytest grades the choices.

The unfinished starter fails until you replace the placeholder in `answers.json`.

## Quiz

### a

What does is_wide_gap(135) return?

- `A`: True
- `B`: False
- `C`: 135
- `D`: 3

Choose exactly one option.

### b1

What does is_wide_gap(131) return?

- `A`: True
- `B`: False
- `C`: 131
- `D`: 1

Choose exactly one option.

### b2

What does is_wide_gap(12) return?

- `A`: True
- `B`: False
- `C`: 12
- `D`: 2

Choose exactly one option.

### c

What does is_wide_gap(num) do in general?

- `A`: It returns False for a one-digit number. For a number with two or more digits, it returns True only when every pair of neighboring digits differs by 2 or more.
- `B`: It returns True for every one-digit number.
- `C`: It returns True when neighboring digits differ by 1.
- `D`: It returns the largest digit.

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
python scripts/run_quiz.py exams/recursion-exam-03/questions/q01
```

On some computers the command is `python3`.

Choose your answers in the window.

Your answers will be saved automatically in `answers.json`.

If a window cannot open, the same command uses the terminal.

Do not edit `answers.json` by hand.

## Check your answers

From the repository root:

```bash
python -m pytest exams/recursion-exam-03/questions/q01
```

---

Previous: Start · Next: [Question 2. Smallest wide-gap value](../q02/README.md)
