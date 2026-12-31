# Question 4. Workshop seats

Mock Exam 01 · Section A · Automated

This is unofficial practice material. It is not an official Mahat examination.

| | |
| --- | --- |
| Question | 4 |
| Section | A |
| Points | 12 |
| Learning objectives | Read attributes of objects. Filter a list of objects. Add matching values. |
| Prerequisites | Classes, lists, and functions |
| Assessment | Automated |

The class `Workshop` is given. Do not change it.

- `code` — an integer
- `topic` — a string
- `seats_taken` — an integer
- `seats_total` — an integer

## Part a — 6 points

Write `total_taken`. Keep this signature:

```python
def total_taken(workshops, topic):
```

`workshops` is a list of `Workshop` objects. Return the sum of `seats_taken` for every workshop whose topic is `topic`. If none match, return `0`.

## Part b — 6 points

Write `print_open_codes`. Keep this signature:

```python
def print_open_codes(workshops, topic, group_size):
```

A workshop is open for the group when its topic is `topic` and `seats_total - seats_taken` is greater than or equal to `group_size`. Print the code of each open workshop, one code per line, in the original list order. If none are open, print nothing.

## Input

A list of workshops, a topic, and a group size.

## Output

`total_taken` returns an integer.

`print_open_codes` prints integers.

## Restrictions

- Do not change the `Workshop` class.
- Keep the function names.
- Keep the original list order when printing.
- Greater than or equal to includes equality.

## Edge cases

- No workshop has the requested topic.
- A workshop with no free seats is not open.
- A group size equal to the free seats is allowed.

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
python -m pytest exams/mock-exam-01/questions/q04
```

The Hebrew page is [README.he.md](README.he.md).

---

Previous: [Question 3. Trace a valley check](../q03/README.md) · Next: [Question 5. Heat jumps in a weather log](../q05/README.md)
