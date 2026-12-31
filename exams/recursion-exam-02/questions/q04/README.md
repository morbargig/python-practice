# Question 4. Explain a digit count

Recursion Exam 02 · Automated

This is unofficial practice material. It is not an official Mahat examination.
It is a topic-specific recursion exam. It is not a complete 97103 paper.

| | |
| --- | --- |
| Question | 4 |
| Identifier | `recursion-exam-02-q04` |
| Difficulty | Intermediate |
| Points | 12 |
| Assessment | Automated |

Assume `n` is an integer greater than or equal to 0.

The function below is given. Do not change it.

```python
def count_big_digits(n):
    if n == 0:
        return 0
    add = 1 if n % 10 > 5 else 0
    return add + count_big_digits(n // 10)
```

Greater than does not include equality.

## Part a — 4 points

Write the returned value of `count_big_digits(17605)`.

## Part b — 4 points

Write the returned value of `count_big_digits(0)` and of `count_big_digits(9)`.

## Part c — 4 points

What does `count_big_digits(n)` do in general? Refer to the case `n == 0`.


## Submit

Write code in `exercise.py` when the question asks for a function. Keep the given names. Remove `raise NotImplementedError` when you write a function.

Start the quiz when the question has a quiz. Leave a value as `null` until you choose.

Print and return stay different. If the question asks for a returned value, return it.

## Test

From the repository root:

```bash
python -m pytest exams/recursion-exam-02/questions/q04
```

A passing test grades the quiz answers. Pytest grades the choices.

The unfinished starter fails until you replace the placeholder in `answers.json`.

## Quiz

### a

What does count_big_digits(17605) return?

- `A`: 1
- `B`: 2
- `C`: 3
- `D`: 5

Choose exactly one option.

### b1

What does count_big_digits(0) return?

- `A`: 0
- `B`: 1
- `C`: 5
- `D`: True

Choose exactly one option.

### b2

What does count_big_digits(9) return?

- `A`: 0
- `B`: 1
- `C`: 9
- `D`: False

Choose exactly one option.

### c

What does count_big_digits(n) do in general?

- `A`: It returns how many digits of n are greater than 5. For n == 0 it returns 0.
- `B`: It returns how many digits of n are greater than or equal to 5.
- `C`: It returns n itself.
- `D`: It returns 1 for every n, including 0.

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
python scripts/run_quiz.py exams/recursion-exam-02/questions/q04
```

On some computers the command is `python3`.

Choose your answers in the window.

Your answers will be saved automatically in `answers.json`.

If a window cannot open, the same command uses the terminal.

Do not edit `answers.json` by hand.

## Check your answers

From the repository root:

```bash
python -m pytest exams/recursion-exam-02/questions/q04
```

---

Previous: [Question 3. Stop at the first non-positive value](../q03/README.md) · Next: [Question 5. Count values with odd digits](../q05/README.md)
