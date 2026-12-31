# Question 1. Trace odd digits with a helper

Recursion Exam 02 · Automated

This is unofficial practice material. It is not an official Mahat examination.
It is a topic-specific recursion exam. It is not a complete 97103 paper.

| | |
| --- | --- |
| Question | 1 |
| Identifier | `recursion-exam-02-q01` |
| Difficulty | Intermediate |
| Points | 12 |
| Assessment | Automated |

Assume `n` is an integer. The functions below are given. Do not change them.

```python
def odd_digits_from(n):
    if n == 0:
        return True
    if (n % 10) % 2 == 0:
        return False
    return odd_digits_from(n // 10)


def all_odd_digits(n):
    if n < 0:
        return False
    if n == 0:
        return False
    return odd_digits_from(n)
```

An odd digit is 1, 3, 5, 7, or 9. Digit 0 is even.

## Part a — 6 points

Trace `all_odd_digits(135)`. Write each call of `odd_digits_from`. Then write the returned value.

## Part b — 3 points

Write the returned value of `all_odd_digits(125)`.

## Part c — 3 points

What does `all_odd_digits(n)` do in general? Refer to a negative number, to 0, and to a positive number.


## Submit

Write code in `exercise.py` when the question asks for a function. Keep the given names. Remove `raise NotImplementedError` when you write a function.

Start the quiz when the question has a quiz. Leave a value as `null` until you choose.

Print and return stay different. If the question asks for a returned value, return it.

## Test

From the repository root:

```bash
python -m pytest exams/recursion-exam-02/questions/q01
```

A passing test grades the quiz answers. Pytest grades the choices.

The unfinished starter fails until you replace the placeholder in `answers.json`.

## Quiz

### a1

What does all_odd_digits(135) return?

- `A`: True
- `B`: False
- `C`: 135
- `D`: 3

Choose exactly one option.

### a2

Which helper calls happen for all_odd_digits(135)?

- `A`: odd_digits_from(135), then 13, then 1, then 0
- `B`: odd_digits_from(135) only
- `C`: odd_digits_from(0) first
- `D`: odd_digits_from(5), then 3, then 1

Choose exactly one option.

### b

What does all_odd_digits(125) return?

- `A`: True
- `B`: False
- `C`: 125
- `D`: 2

Choose exactly one option.

### c

What does all_odd_digits(n) do in general?

- `A`: It returns False for a negative number and for 0. For a positive number, it returns True only when every digit is odd.
- `B`: It returns True for 0.
- `C`: It returns True for every negative number.
- `D`: It returns the count of odd digits.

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
python scripts/run_quiz.py exams/recursion-exam-02/questions/q01
```

On some computers the command is `python3`.

Choose your answers in the window.

Your answers will be saved automatically in `answers.json`.

If a window cannot open, the same command uses the terminal.

Do not edit `answers.json` by hand.

## Check your answers

From the repository root:

```bash
python -m pytest exams/recursion-exam-02/questions/q01
```

---

Previous: Start · Next: [Question 2. Search a list by recursion](../q02/README.md)
