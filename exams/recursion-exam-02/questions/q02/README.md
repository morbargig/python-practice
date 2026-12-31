# Question 2. Search a list by recursion

Recursion Exam 02 · Automated

This is unofficial practice material. It is not an official Mahat examination.
It is a topic-specific recursion exam. It is not a complete 97103 paper.

| | |
| --- | --- |
| Question | 2 |
| Identifier | `recursion-exam-02-q02` |
| Difficulty | Intermediate |
| Points | 12 |
| Assessment | Automated |

Assume `values` is a list of integers. The list may be empty. `limit` is an integer.

The function below is given. Do not change it.

```python
def first_above(values, limit, index=0):
    if index == len(values):
        return -1
    if values[index] > limit:
        return values[index]
    return first_above(values, limit, index + 1)
```

Greater than does not include equality.

## Part a — 6 points

The list is `values = [2, 9, 4, 11]`. Trace `first_above(values, 8)`. Write the returned value.

## Part b — 6 points

What does `first_above` do in general? Include the empty list and the case where no element is greater than `limit`.


## Submit

Write code in `exercise.py` when the question asks for a function. Keep the given names. Remove `raise NotImplementedError` when you write a function.

Start the quiz when the question has a quiz. Leave a value as `null` until you choose.

Print and return stay different. If the question asks for a returned value, return it.

## Test

From the repository root:

```bash
python -m pytest exams/recursion-exam-02/questions/q02
```

A passing test grades the quiz answers. Pytest grades the choices.

The unfinished starter fails until you replace the placeholder in `answers.json`.

## Quiz

### a

The list is values = [2, 9, 4, 11]. What does first_above(values, 8) return?

- `A`: 2
- `B`: 9
- `C`: 11
- `D`: -1

Choose exactly one option.

### b1

What does first_above return for an empty list?

- `A`: -1
- `B`: 0
- `C`: True
- `D`: limit

Choose exactly one option.

### b2

What does first_above do in general?

- `A`: It returns the first element greater than limit, or -1 if no such element exists.
- `B`: It returns the last element greater than limit.
- `C`: It returns True when every element is greater than limit.
- `D`: It returns the index of the first element equal to limit.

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
python scripts/run_quiz.py exams/recursion-exam-02/questions/q02
```

On some computers the command is `python3`.

Choose your answers in the window.

Your answers will be saved automatically in `answers.json`.

If a window cannot open, the same command uses the terminal.

Do not edit `answers.json` by hand.

## Check your answers

From the repository root:

```bash
python -m pytest exams/recursion-exam-02/questions/q02
```

---

Previous: [Question 1. Trace odd digits with a helper](../q01/README.md) · Next: [Question 3. Stop at the first non-positive value](../q03/README.md)
