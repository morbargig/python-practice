# Question 9. Museum exhibits

Mock Exam 01 · Section C · Automated

This is unofficial practice material. It is not an official Mahat examination.

| | |
| --- | --- |
| Question | 9 |
| Section | C |
| Points | 17 |
| Learning objectives | Connect several classes. Validate state before a change. Collect names with methods. |
| Prerequisites | Classes, lists, and methods |
| Assessment | Automated |

`Visitor` is given. Do not change it. It stores `full_name` and `age`.

`Exhibit` stores `title`, `min_age`, `capacity`, and a list `visitors`.

`Museum` stores `name` and a list `exhibits`. The `Museum` constructor is given.

## Part a — 9 points

1. Write the `Exhibit` constructor. Store the three given values and an empty visitors list.
2. Write `add_visitor(self, visitor)`. Add the visitor only when there is a free place and `visitor.age` is greater than or equal to `min_age`. Return `True` if the visitor was added. Otherwise return `False`.
3. An exhibit is a **family exhibit** when it has at least one visitor and more than half of its visitors are younger than 12. Write `is_family_exhibit`. Return `True` or `False`. If there are no visitors, return `False`.

## Part b — 8 points

1. Write `print_sold_out` on `Museum`. Print the title of every exhibit that has no free place, one title per line, in list order.
2. Write `family_exhibit_titles` on `Museum`. Return a new list of the titles of the family exhibits. If none match, return an empty list.

## Restrictions

- Keep the class names and the attribute names.
- Do not change `Visitor`.
- Greater than or equal to includes equality.
- Younger than 12 does not include 12.

## Edge cases

- A full exhibit.
- Age equal to `min_age`.
- An exhibit with no visitors.
- Exactly half of the visitors younger than 12.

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
python -m pytest exams/mock-exam-01/questions/q09
```

The Hebrew page is [README.he.md](README.he.md).

---

Previous: [Question 8. Layered matrices](../q08/README.md) · Next: [Question 10. Falling numbers by recursion](../q10/README.md)
