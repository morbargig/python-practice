# Question 9. Ferry cabins

Mock Exam 02 · Section C · Automated

This is unofficial practice material. It is not an official Mahat examination.

| | |
| --- | --- |
| Question | 9 |
| Section | C |
| Points | 17 |
| Learning objectives | Connect several classes. Validate state before a change. Collect names with methods. |
| Prerequisites | Classes, lists, and methods |
| Assessment | Automated |

`Passenger` is given. Do not change it. It stores `full_name` and `ticket`.

A ticket is `'A'` adult, `'C'` child, or `'S'` senior.

`Cabin` stores `code`, `capacity`, and a list `passengers`.

`Ferry` stores `name` and a list `cabins`. The `Ferry` constructor is given.

## Part a — 9 points

1. Write the `Cabin` constructor. Store the two given values and an empty passengers list.
2. Write `add_passenger(self, passenger)`. Add the passenger only when there is a free place and `passenger.ticket` is `'A'`, `'C'`, or `'S'`. Return `True` if the passenger was added. Otherwise return `False`.
3. A cabin is a **night cabin** when it has at least one passenger and more than half of its passengers have ticket `'S'`. Write `is_night_cabin`. Return `True` or `False`. If there are no passengers, return `False`.

## Part b — 8 points

1. Write `print_full_cabins` on `Ferry`. Print the code of every cabin that has no free place, one code per line, in list order.
2. Write `night_cabin_codes` on `Ferry`. Return a new list of the codes of the night cabins. If none match, return an empty list.

## Restrictions

- Keep the class names and the attribute names.
- Do not change `Passenger`.
- More than half does not include exactly half.

## Edge cases

- A full cabin.
- An unknown ticket.
- A cabin with no passengers.
- Exactly half of the passengers with ticket `'S'`.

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
python -m pytest exams/mock-exam-02/questions/q09
```

The Hebrew page is [README.he.md](README.he.md).

---

Previous: [Question 8. Framed matrices](../q08/README.md) · Next: [Question 10. Step numbers by recursion](../q10/README.md)
