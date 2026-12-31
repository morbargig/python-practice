# Question 9. Hotel rooms

Mock Exam 03 · Section C · Automated

This is unofficial practice material. It is not an official Mahat examination.

| | |
| --- | --- |
| Question | 9 |
| Section | C |
| Points | 17 |
| Learning objectives | Connect several classes. Validate state before a change. Collect names with methods. |
| Prerequisites | Classes, lists, and methods |
| Assessment | Automated |

`Guest` is given. Do not change it. It stores `full_name` and `kind`.

A kind is `'A'` adult, `'C'` child, or `'S'` senior.

`Room` stores `code`, `capacity`, and a list `guests`.

`Hotel` stores `name` and a list `rooms`. The `Hotel` constructor is given.

## Part a — 9 points

1. Write the `Room` constructor. Store the two given values and an empty guests list.
2. Write `add_guest(self, guest)`. Add the guest only when there is a free place and `guest.kind` is `'A'`, `'C'`, or `'S'`. Return `True` if the guest was added. Otherwise return `False`.
3. A room is a **family room** when it has at least one guest and more than half of its guests have kind `'C'`. Write `is_family_room`. Return `True` or `False`. If there are no guests, return `False`.

## Part b — 8 points

1. Write `print_full_rooms` on `Hotel`. Print the code of every room that has no free place, one code per line, in list order.
2. Write `family_room_codes` on `Hotel`. Return a new list of the codes of the family rooms. If none match, return an empty list.

## Restrictions

- Keep the class names and the attribute names.
- Do not change `Guest`.
- More than half does not include exactly half.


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
python -m pytest exams/mock-exam-03/questions/q09
```

The Hebrew page is [README.he.md](README.he.md).

---

Previous: [Question 8. Rim matrices](../q08/README.md) · Next: [Question 10. Level numbers by recursion](../q10/README.md)
