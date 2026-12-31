# Question 3. Reverse a range with two indexes

Recursion Exam 03 · Automated

This is unofficial practice material. It is not an official Mahat examination.
It is a topic-specific recursion exam. It is not a complete 97103 paper.

| | |
| --- | --- |
| Question | 3 |
| Identifier | `recursion-exam-03-q03` |
| Difficulty | Advanced |
| Points | 20 |
| Assessment | Automated |

Assume `values` is a list of integers. `left` and `right` are indexes. Assume `0 <= left` and `right < len(values)`. The function may receive `left` greater than `right`.

The function below is given. Do not change it.

```python
def reverse_range(values, left, right):
    if left >= right:
        return
    values[left], values[right] = values[right], values[left]
    reverse_range(values, left + 1, right - 1)
```

This function changes the original list. It does not create a new list. It does not return a result value.

## Part a — 8 points

The list is `values = [4, 7, 1, 9, 2]`. Trace `reverse_range(values, 1, 3)`. Write the list after the call.

## Part b — 6 points

Write the list after `reverse_range(values, 0, 4)` if `values` starts as `[4, 7, 1, 9, 2]`.

## Part c — 6 points

What does `reverse_range` do in general? Explain the base case `left >= right`.


## Submit

Write code in `exercise.py` when the question asks for a function. Keep the given names. Remove `raise NotImplementedError` when you write a function.

Start the quiz when the question has a quiz. Leave a value as `null` until you choose.

Print and return stay different. If the question asks for a returned value, return it.

## Test

From the repository root:

```bash
python -m pytest exams/recursion-exam-03/questions/q03
```

A passing test grades the quiz answers. Pytest grades the choices.

The unfinished starter fails until you replace the placeholder in `answers.json`.

## Quiz

### a

values starts as [4, 7, 1, 9, 2]. What is the list after reverse_range(values, 1, 3)?

- `A`: [4, 9, 1, 7, 2]
- `B`: [4, 7, 1, 9, 2]
- `C`: [2, 9, 1, 7, 4]
- `D`: [4, 7, 9, 1, 2]

Choose exactly one option.

### b

values starts as [4, 7, 1, 9, 2]. What is the list after reverse_range(values, 0, 4)?

- `A`: [2, 9, 1, 7, 4]
- `B`: [4, 9, 1, 7, 2]
- `C`: [4, 7, 1, 9, 2]
- `D`: [2, 7, 1, 9, 4]

Choose exactly one option.

### c1

What does reverse_range do in general?

- `A`: It changes the original list by reversing the elements from index left through index right.
- `B`: It creates a new reversed list and leaves the original unchanged.
- `C`: It returns the reversed range.
- `D`: It sorts the range.

Choose exactly one option.

### c2

What does the base case left >= right do?

- `A`: It stops the recursion and leaves the list as it is at that moment.
- `B`: It swaps left and right one more time.
- `C`: It returns the reversed list.
- `D`: It raises an error.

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
python scripts/run_quiz.py exams/recursion-exam-03/questions/q03
```

On some computers the command is `python3`.

Choose your answers in the window.

Your answers will be saved automatically in `answers.json`.

If a window cannot open, the same command uses the terminal.

Do not edit `answers.json` by hand.

## Check your answers

From the repository root:

```bash
python -m pytest exams/recursion-exam-03/questions/q03
```

---

Previous: [Question 2. Smallest wide-gap value](../q02/README.md) · Next: [Question 4. Write a recursive all-values check](../q04/README.md)
