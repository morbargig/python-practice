# Question 1. Trace a digit product

Recursion Exam 01 · Automated

This is unofficial practice material. It is not an official Mahat examination.
It is a topic-specific recursion exam. It is not a complete 97103 paper.

| | |
| --- | --- |
| Question | 1 |
| Identifier | `recursion-exam-01-q01` |
| Difficulty | Beginner |
| Points | 10 |
| Assessment | Automated |

Assume `n` is an integer greater than or equal to 0.

The function below is given. Do not change it.

```python
def digit_product(n):
    if n < 10:
        return n
    return (n % 10) * digit_product(n // 10)
```

## Part a — 6 points

Trace `digit_product(234)`. Write each call and the value returned by that call. Then write the returned value of `digit_product(234)`.

Use this table:

| Call | `n` | Base case? | Returned value |
| --- | --- | --- | --- |
|  |  |  |  |

## Part b — 4 points

Write the returned value of `digit_product(105)`.


## Submit

Write code in `exercise.py` when the question asks for a function. Keep the given names. Remove `raise NotImplementedError` when you write a function.

Start the quiz when the question has a quiz. Leave a value as `null` until you choose.

Print and return stay different. If the question asks for a returned value, return it.

## Test

From the repository root:

```bash
python -m pytest exams/recursion-exam-01/questions/q01
```

A passing test grades the quiz answers. Pytest grades the choices.

The unfinished starter fails until you replace the placeholder in `answers.json`.

## Quiz

### a1

In the trace of digit_product(234), which call is the base case?

- `A`: digit_product(2)
- `B`: digit_product(23)
- `C`: digit_product(234)
- `D`: digit_product(4)

Choose exactly one option.

### a2

What does digit_product(23) return during that trace?

- `A`: 6
- `B`: 2
- `C`: 3
- `D`: 5

Choose exactly one option.

### a3

What is the returned value of digit_product(234)?

- `A`: 9
- `B`: 24
- `C`: 234
- `D`: 0

Choose exactly one option.

### b

What is the returned value of digit_product(105)?

- `A`: 0
- `B`: 5
- `C`: 6
- `D`: 105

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
python scripts/run_quiz.py exams/recursion-exam-01/questions/q01
```

On some computers the command is `python3`.

Choose your answers in the window.

Your answers will be saved automatically in `answers.json`.

If a window cannot open, the same command uses the terminal.

Do not edit `answers.json` by hand.

## Check your answers

From the repository root:

```bash
python -m pytest exams/recursion-exam-01/questions/q01
```

---

Previous: Start · Next: [Question 2. Trace a positive count](../q02/README.md)
