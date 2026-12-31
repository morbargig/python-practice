# Question 5. Trace calls and returns

Recursion Exam 01 · Automated

This is unofficial practice material. It is not an official Mahat examination.
It is a topic-specific recursion exam. It is not a complete 97103 paper.

| | |
| --- | --- |
| Question | 5 |
| Identifier | `recursion-exam-01-q05` |
| Difficulty | Beginner |
| Points | 10 |
| Assessment | Automated |

Assume `n` is an integer greater than or equal to 0.

The function below is given. Do not change it.

```python
def show(n):
    if n == 0:
        print("stop")
        return
    print("call", n)
    show(n - 1)
    print("back", n)
```

Print and return stay different. This function prints. It does not return a result value.

## Part a — 6 points

Trace `show(2)`. Write every printed line, in order.

## Part b — 4 points

Name the base case. Explain why `print("back", n)` runs after the recursive call.


## Submit

Write code in `exercise.py` when the question asks for a function. Keep the given names. Remove `raise NotImplementedError` when you write a function.

Start the quiz when the question has a quiz. Leave a value as `null` until you choose.

Print and return stay different. If the question asks for a returned value, return it.

## Test

From the repository root:

```bash
python -m pytest exams/recursion-exam-01/questions/q05
```

A passing test grades the quiz answers. Pytest grades the choices.

The unfinished starter fails until you replace the placeholder in `answers.json`.

## Quiz

### a

Which printed lines does show(2) write, in order?

- `A`: call 2 / call 1 / stop / back 1 / back 2
- `B`: stop / call 1 / call 2 / back 1 / back 2
- `C`: call 2 / call 1 / back 1 / back 2 / stop
- `D`: call 2 / stop / back 2

Choose exactly one option.

### b1

What is the base case of show?

- `A`: n == 0
- `B`: n == 2
- `C`: n < 0
- `D`: There is no base case

Choose exactly one option.

### b2

Why does print("back", n) run after the recursive call?

- `A`: The recursive call must finish before the next line of the current call runs.
- `B`: print always runs before a recursive call.
- `C`: The base case prints back.
- `D`: Python prints every line in reverse order.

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
python scripts/run_quiz.py exams/recursion-exam-01/questions/q05
```

On some computers the command is `python3`.

Choose your answers in the window.

Your answers will be saved automatically in `answers.json`.

If a window cannot open, the same command uses the terminal.

Do not edit `answers.json` by hand.

## Check your answers

From the repository root:

```bash
python -m pytest exams/recursion-exam-01/questions/q05
```

---

Previous: [Question 4. First even value](../q04/README.md) · Next: End
