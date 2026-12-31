# Question 4. First even value

Recursion Exam 01 · Automated

This is unofficial practice material. It is not an official Mahat examination.
It is a topic-specific recursion exam. It is not a complete 97103 paper.

| | |
| --- | --- |
| Question | 4 |
| Identifier | `recursion-exam-01-q04` |
| Difficulty | Easy |
| Points | 10 |
| Assessment | Automated |

Assume `values` is a list of integers. The list may be empty. An even integer has remainder 0 after division by 2. Negative even numbers count as even. Zero is even.

## Task — 10 points

Write `first_even`. Keep this signature:

```python
def first_even(values, index=0):
```

Return the first even element from `index` to the end of the list. If there is no even element, return `-1`. Use recursion. Do not use a loop in `first_even`. Do not change the original list.

A call with the default index walks the whole list.


## Submit

Write `first_even` in `exercise.py`. Keep the given names. Remove `raise NotImplementedError` when you write the function.

Print and return stay different. If the question asks for a returned value, return it.

## Test

From the repository root:

```bash
python -m pytest exams/recursion-exam-01/questions/q04
```

A passing test checks the public cases named in the test file. It does not prove that every restriction was followed.

The unfinished starter fails until you write the program.

---

Previous: [Question 3. Count digits by recursion](../q03/README.md) · Next: [Question 5. Trace calls and returns](../q05/README.md)
