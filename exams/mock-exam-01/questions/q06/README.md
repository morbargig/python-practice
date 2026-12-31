# Question 6. Bike rental stations

Mock Exam 01 · Section B · Automated

This is unofficial practice material. It is not an official Mahat examination.

| | |
| --- | --- |
| Question | 6 |
| Section | B |
| Points | 15 |
| Learning objectives | Write a constructor with validation. Aggregate values in a method. Find one district. |
| Prerequisites | Classes, constructors, and lists |
| Assessment | Automated |

`Rental` stores:

- `rider` — a string
- `hours` — a float
- `bike_kind` — `'C'` city, `'E'` electric, or `'K'` kids

`Station` stores `station_id`, `district`, and a list `rentals`. The `Station` constructor is given.

## Part a — 3 points

Write the `Rental` constructor. Keep this signature:

```python
def __init__(self, rider, hours, bike_kind):
```

- If `hours` is not greater than 0, store `1.0`.
- If `bike_kind` is not `'C'`, `'E'`, or `'K'`, store `'C'`.
- Store `rider` as given.

## Part b — 6 points

Write `hours_for_kind` on `Station`. Keep this signature:

```python
def hours_for_kind(self, kind):
```

Return the total hours of rentals whose `bike_kind` is `kind`. If there are none, return `0`.

## Part c — 6 points

Write `print_busiest_district`. Keep this signature:

```python
def print_busiest_district(stations, kind):
```

Print the district of the station with the highest total hours for `kind`. Assume each district appears at most once. Assume the list is not empty. Assume one station has a strictly highest total.

## Restrictions

- Keep the class names and the attribute names.
- Do not change the given `Station` constructor.

## Edge cases

- Hours that are not greater than 0.
- An unknown bike kind.
- A station with no rentals of that kind.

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
python -m pytest exams/mock-exam-01/questions/q06
```

The Hebrew page is [README.he.md](README.he.md).

---

Previous: [Question 5. Heat jumps in a weather log](../q05/README.md) · Next: [Question 7. Trace a reverse window score](../q07/README.md)
