# Question 2. Trace a positive count

Recursion Exam 01 · Automated

This is unofficial practice material. It is not an official Mahat examination.
It is a topic-specific recursion exam. It is not a complete 97103 paper.

| | |
| --- | --- |
| Question | 2 |
| Identifier | `recursion-exam-01-q02` |
| Difficulty | Beginner |
| Points | 10 |
| Assessment | Automated |

Assume `values` is a list of integers. The list may be empty. `index` is a valid start index, or `len(values)`.

The function below is given. Do not change it.

```python
def count_positive_from(values, index):
    if index == len(values):
        return 0
    if values[index] > 0:
        return 1 + count_positive_from(values, index + 1)
    return count_positive_from(values, index + 1)
```

Greater than does not include equality. Zero is not greater than 0.

## Part a — 6 points

The list is `values = [3, -1, 0, 4]`.

Trace `count_positive_from(values, 0)`. Write each call. Then write the returned value.

## Part b — 4 points

Write the returned value of `count_positive_from(values, 2)` for the same list.


## Submit

Write code in `exercise.py` when the question asks for a function. Keep the given names. Remove `raise NotImplementedError` when you write a function.

Start the quiz when the question has a quiz. Leave a value as `null` until you choose.

Print and return stay different. If the question asks for a returned value, return it.

## Test

From the repository root:

```bash
python -m pytest exams/recursion-exam-01/questions/q02
```

A passing test grades the quiz answers. Pytest grades the choices.

The unfinished starter fails until you replace the placeholder in `answers.json`.

## Quiz

### a1

The list is values = [3, -1, 0, 4]. What does count_positive_from(values, 0) return?

- `A`: 1
- `B`: 2
- `C`: 3
- `D`: 4

Choose exactly one option.

### a2

Which values in that list are counted as positive?

- `A`: 3 and 4
- `B`: 3, -1, and 4
- `C`: 0 and 4
- `D`: every value

Choose exactly one option.

### b

What does count_positive_from(values, 2) return for the same list?

- `A`: 0
- `B`: 1
- `C`: 2
- `D`: 4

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
python scripts/run_quiz.py exams/recursion-exam-01/questions/q02
```

On some computers the command is `python3`.

Choose your answers in the window.

Your answers will be saved automatically in `answers.json`.

If a window cannot open, the same command uses the terminal.

Do not edit `answers.json` by hand.

## Check your answers

From the repository root:

```bash
python -m pytest exams/recursion-exam-01/questions/q02
```

---

Previous: [Question 1. Trace a digit product](../q01/README.md) · Next: [Question 3. Count digits by recursion](../q03/README.md)
