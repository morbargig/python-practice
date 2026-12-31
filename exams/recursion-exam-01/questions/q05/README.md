# Question 5. Trace calls and returns

This is unofficial practice material. It is not an official Mahat examination.
It is a topic-specific recursion exam. It is not a complete 97103 paper.

| | |
| --- | --- |
| Question | 5 |
| Identifier | `recursion-exam-01-q05` |
| Difficulty | Beginner |
| Points | 10 |
| Assessment | Manual |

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

Write a trace or an explanation in `answer.md` when the question asks for one. Keep the line `Answer:`. Replace `Write your explanation here.`

Print and return stay different. If the question asks for a returned value, return it.

## Test

From the repository root:

```bash
python -m pytest exams/recursion-exam-01/questions/q05
```

A passing test checks that `answer.md` was started. It does not grade a written trace. The instructor grades written work.

The unfinished starter fails until you replace the placeholder in `answer.md`.
