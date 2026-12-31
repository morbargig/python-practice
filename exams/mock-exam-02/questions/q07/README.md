# Question 7. Trace a shifted match score

Mock Exam 02 · Section B · Automated

This is unofficial practice material. It is not an official Mahat examination.

| | |
| --- | --- |
| Question | 7 |
| Section | B |
| Points | 15 |
| Learning objectives | Trace string indexing. Explain a matching pattern. Reason about a changed condition. |
| Prerequisites | Strings, lists, and tracing |
| Assessment | Automated |

The functions below are given. Do not change them.

```python
def shift_score(left, right):
    score = 0
    index = 0
    while index + 1 < len(left) and index < len(right):
        if left[index + 1] == right[index]:
            score += 1
        index += 1
    return score


def relay_ok(words):
    for index in range(len(words) - 1):
        if shift_score(words[index], words[index + 1]) < 2:
            return False
    return True
```

## Part a — 8 points

1. Trace `shift_score("stone", "tone")`. Show `index`, `score`, and the two compared characters on each pass.
2. Give two different strings whose score is 3.
3. What does `shift_score` do in general?

## Part b — 7 points

1. Trace `relay_ok(["stone", "tone", "ones", "nest"])` and write the returned value.
2. The condition changes to `shift_score(words[index], words[index + 1]) != 2`. Give a list of four words for which the changed `relay_ok` returns `True`.

Choose the quiz answers in `answers.json`. Leave a value as `null` until you choose.

## Steps

1. Read the problem.
2. Identify the input.
3. Identify the expected output.
4. Design the algorithm.
5. Trace the algorithm by hand.
6. Write the code.
7. Test the result.
8. Check the edge cases.
9. Explain the solution.

## Test

From the repository root:

```bash
python -m pytest exams/mock-exam-02/questions/q07
```

The Hebrew page is [README.he.md](README.he.md).

## Quiz

### a1

What is the returned value of shift_score("stone", "tone")?

- `A`: 0
- `B`: 2
- `C`: 3
- `D`: 4

Choose exactly one option.

### a2

On the first pass of that call, which two characters are compared?

- `A`: t and t
- `B`: s and t
- `C`: e and e
- `D`: o and o

Choose exactly one option.

### a3

Which pair of different strings has shift_score 3?

- `A`: "tone" and "ones"
- `B`: "stone" and "tone"
- `C`: "ab" and "cd"
- `D`: "aaa" and "bbb"

Choose exactly one option.

### a4

What does shift_score do in general?

- `A`: It counts positions where left[index + 1] equals right[index].
- `B`: It counts equal characters at the same index.
- `C`: It returns True when right is a suffix of left.
- `D`: It returns the length of left.

Choose exactly one option.

### b1

What is the returned value of relay_ok(["stone", "tone", "ones", "nest"])?

- `A`: True
- `B`: False
- `C`: 4
- `D`: 2

Choose exactly one option.

### b2

The condition changes to shift_score(...) != 2. Which list of four words makes the changed relay_ok return True?

- `A`: ["abcd", "xxxx", "abcd", "xxxx"]
- `B`: ["stone", "tone", "ones", "nest"]
- `C`: ["abcd", "bcxx", "xxxx", "abcd"]
- `D`: ["tone", "onxx", "xxxx", "tone"]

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
python scripts/run_quiz.py exams/mock-exam-02/questions/q07
```

On some computers the command is `python3`.

Choose your answers in the window.

Your answers will be saved automatically in `answers.json`.

If a window cannot open, the same command uses the terminal.

Do not edit `answers.json` by hand.

## Check your answers

From the repository root:

```bash
python -m pytest exams/mock-exam-02/questions/q07
```

---

Previous: [Question 6. Language course lessons](../q06/README.md) · Next: [Question 8. Framed matrices](../q08/README.md)
