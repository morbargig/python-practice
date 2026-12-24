# Question 7. Trace a reverse window score

This is unofficial practice material. It is not an official Mahat examination.

| | |
| --- | --- |
| Question | 7 |
| Section | B |
| Points | 15 |
| Learning objectives | Trace string indexing. Explain a matching pattern. Reason about a changed condition. |
| Prerequisites | Strings, lists, and tracing |
| Assessment | Manual |

The functions below are given. Do not change them.

```python
def window_score(left, right):
    score = 0
    index = 0
    while index < len(left) and index < len(right):
        if left[index] == right[len(right) - 1 - index]:
            score += 1
        index += 1
    return score


def chain_ok(words):
    for index in range(len(words) - 1):
        if window_score(words[index], words[index + 1]) < 2:
            return False
    return True
```

## Part a — 8 points

1. Trace `window_score("lamp", "metal")`. Show `index`, `score`, and the two compared characters on each pass.
2. Give two different strings whose score is 3.
3. What does `window_score` do in general?

## Part b — 7 points

1. Trace `chain_ok(["lamp", "metal", "late", "time"])` and write the returned value.
2. The condition changes to `window_score(words[index], words[index + 1]) != 2`. Give a list of four words for which the changed `chain_ok` returns `True`.

Write the answers in `answer.md`.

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
python -m pytest exams/mock-exam-01/questions/q07
```

The Hebrew page is [README.he.md](README.he.md).
