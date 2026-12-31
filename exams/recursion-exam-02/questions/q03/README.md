# Question 3. Stop at the first non-positive value

Recursion Exam 02 · Automated

This is unofficial practice material. It is not an official Mahat examination.
It is a topic-specific recursion exam. It is not a complete 97103 paper.

| | |
| --- | --- |
| Question | 3 |
| Identifier | `recursion-exam-02-q03` |
| Difficulty | Intermediate |
| Points | 12 |
| Assessment | Automated |

Assume `values` is a list of integers. The list may be empty. A positive number is greater than 0.

The function below is given. Do not change it.

```python
def all_positive(values, index=0):
    if index == len(values):
        return True
    if values[index] <= 0:
        return False
    return all_positive(values, index + 1)
```

## Part a — 6 points

Write the returned value of `all_positive([2, 5, 1])` and of `all_positive([2, 0, 1])`. You do not need a full table for the second call, but name the call that stops the walk.

## Part b — 6 points

Explain the two base cases. Why can the function return `False` before it reaches the end of the list?


## Submit

Write code in `exercise.py` when the question asks for a function. Keep the given names. Remove `raise NotImplementedError` when you write a function.

Start the quiz when the question has a quiz. Leave a value as `null` until you choose.

Print and return stay different. If the question asks for a returned value, return it.

## Test

From the repository root:

```bash
python -m pytest exams/recursion-exam-02/questions/q03
```

A passing test grades the quiz answers. Pytest grades the choices.

The unfinished starter fails until you replace the placeholder in `answers.json`.

## Quiz

### a1

What does all_positive([2, 5, 1]) return?

- `A`: True
- `B`: False
- `C`: 2
- `D`: -1

Choose exactly one option.

### a2

What does all_positive([2, 0, 1]) return?

- `A`: True
- `B`: False
- `C`: 0
- `D`: 1

Choose exactly one option.

### a3

Which call stops the walk for all_positive([2, 0, 1])?

- `A`: all_positive([2, 0, 1], 1), because 0 is not greater than 0
- `B`: all_positive([2, 0, 1], 0), because 2 is positive
- `C`: all_positive([2, 0, 1], 3), the end of the list
- `D`: The walk never stops

Choose exactly one option.

### b1

Which statements name the two base cases?

- `A`: index == len(values) returns True
- `B`: values[index] <= 0 returns False
- `C`: index == 0 returns True
- `D`: the list is sorted

Select every correct option.

### b2

Why can the function return False before it reaches the end of the list?

- `A`: A non-positive element makes the current call return False without checking later elements.
- `B`: The function always returns False on the first element.
- `C`: The function returns False only at the end of the list.
- `D`: The function cannot return False.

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
python scripts/run_quiz.py exams/recursion-exam-02/questions/q03
```

On some computers the command is `python3`.

Choose your answers in the window.

Your answers will be saved automatically in `answers.json`.

If a window cannot open, the same command uses the terminal.

Do not edit `answers.json` by hand.

## Check your answers

From the repository root:

```bash
python -m pytest exams/recursion-exam-02/questions/q03
```

---

Previous: [Question 2. Search a list by recursion](../q02/README.md) · Next: [Question 4. Explain a digit count](../q04/README.md)
