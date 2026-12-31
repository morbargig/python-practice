# Recursion synchronization report

This report checks that GitHub, Gamma, and NotebookLM use the same recursion lesson.

Subject id: `py.m14.recursion`.

The source of truth is [lesson-contract.md](lesson-contract.md).

`mystery` is the digit-sum function:

```python
def mystery(n):
    if n == 0:
        return 0
    return n % 10 + mystery(n // 10)
```

## Locked examples

| Lesson concept | GitHub source file | Gamma slide number | Podcast section | Verified expected result |
| --- | --- | --- | --- | --- |
| What is recursion? | [README.md](../README.md), [study-guide.md](../materials/study-guide.md) | 1 | What is recursion? | A function calls itself. |
| Base case and recursive case | [lesson-contract.md](lesson-contract.md), [study-guide.md](../materials/study-guide.md) | 2 | Base case and recursive case | `countdown` stops when `n <= 0`. |
| Recursive countdown calls | [examples.py](../examples.py), [exercises/01-recursive-countdown](../exercises/01-recursive-countdown/README.md) | 3 | Recursive countdown calls | `countdown(3)` prints 3, 2, 1, Done. |
| Recursive summation and returning values | [examples.py](../examples.py), [exercises/02-recursive-sum-to-n](../exercises/02-recursive-sum-to-n/README.md) | 4 | Recursive summation and returning values | `sum_to_n(3)` returns 6. |
| Factorial trace table | [lesson-contract.md](lesson-contract.md), [exercises/03-factorial](../exercises/03-factorial/README.md) | 5 | Factorial trace table | `factorial(4)` returns 24. |
| Recursion with lists | [examples.py](../examples.py), [exercises/05-sum-list-elements](../exercises/05-sum-list-elements/README.md) | 6 | Recursion with lists | `sum_list([4, 7, 2])` returns 13. |
| Common recursion mistakes | [study-guide.md](../materials/study-guide.md), [lesson-contract.md](lesson-contract.md) | 7 | Common recursion mistakes | Missing base case, same input, print instead of return, factorial base 0. |
| Recursion versus loops and Big-O | [lesson-contract.md](lesson-contract.md), [study-guide.md](../materials/study-guide.md) | 8 | Recursion versus loops and Big-O | First functions: time O(n), auxiliary space O(n). |
| Original MAHAT 97103-style quiz | [exam-style-practice.md](../materials/exam-style-practice.md), [lesson-contract.md](lesson-contract.md) | 9 | Original MAHAT 97103-style quiz | `mystery(246)` returns 12. Rising-pair quiz has no public answer key. |
| Summary and GitHub homework | [README.md](../README.md), [homework.md](../materials/homework.md) | 10 | Summary and GitHub homework | Six exercises, then the locked outputs 3, 2, 1, Done, 6, 24, 13, 12. |

## Function definitions

| Function | Parameters | Base case | Result style |
| --- | --- | --- | --- |
| `countdown` | `n` | `n <= 0`, print `Done` | print |
| `sum_to_n` | `n` | `n == 0`, return 0 | return |
| `factorial` | `n` | `n == 0`, return 1 | return |
| `sum_list` | `values, index=0` | `index == len(values)`, return 0 | return |
| `mystery` | `n` | `n == 0`, return 0 | return |

## Exercise checks

| Exercise | README example | Tests expect | Edge cases documented |
| --- | --- | --- | --- |
| Recursive Countdown | input 4 prints 4, 3, 2, 1, Done | same printed lines, plus 1, 0, and negative | 0, negative, 1 |
| Sum to N | `sum_to_n(3)` returns 6 | 3, 1, 0, 5 and printed 6 or 0 | 0 and 1 |
| Factorial | `factorial(5)` returns 120 | 5, 1, 0, 3 and printed 120 or 1 | 0 and 1 |
| Count List Elements | `count_items([5, 1, 8])` returns 3 | that list, one element, empty list | empty list, one element |
| Sum List Elements | `sum_list([4, 7, 2])` returns 13 | that list, negative value, empty list | empty list, negative number |
| Count Target Occurrences | `count_target([5, 1, 5, 2], 5)` returns 2 | that list, missing target, empty list, all matches | empty list, missing target, every element matches |

Correct temporary implementations passed. Incorrect temporary implementations failed. Unfinished starters failed as unfinished. Those temporary programs are not stored in this repository.

## Curriculum

- Recursion is registered as `py.m14.recursion`.
- Recursion lives in module `py.m03`.
- Module `py.m14` is `planned`.
- Recursion is `implemented`.
- Stacks, queues, backtracking, dynamic programming, and graphs stay `planned`.
- Study order starts at `py.m14.rec.e01` and continues through the reading, tracing, and exam-style exercises on the subject page.
- The later exercises keep the same subject id, `py.m14.recursion`.
- The old folder `practices/14-expert-algorithms/recursion/` is not kept.

## Deviations

- Exercise READMEs use their own practice inputs, such as countdown from 4 and factorial of 5. The locked lesson examples stay `countdown(3)`, `sum_to_n(3)`, `factorial(4)`, `sum_list([4, 7, 2])`, and `mystery(246)`.
- `mystery` is a tracing example. It is not a seventh graded exercise.
- Public tests check printed lines or returned values. They do not prove that a student used recursion.
- The rising-pair quiz has no public answer key.
- The ZIP package named in the earlier task was not present in the workspace. This lesson was aligned to the locked examples and the repository architecture.
- No official Mahat syllabus was supplied. The exam-style page is unofficial.

## Validation

Locked examples were run in Python. `examples.py` printed:

```text
3
2
1
Done
6
24
13
12
```

Each exercise README example was run with a temporary correct program. Those programs are not stored in this repository.

| Check | Result |
| --- | --- |
| Correct temporary implementations | All six exercise folders passed |
| Incorrect temporary implementations | All six exercise folders failed |
| Unfinished starters | All six exercise folders failed as unfinished |
| `python -m pytest tests -q` | 55 passed |
| `python scripts/validate_repo.py` | passed |
| `python scripts/validate_student_readiness.py` | passed for 192 published exercises |
| Mock exam validators | both passed |
| Mock exam tests | 24 passed and 24 passed |
| Notebook demonstrations | passed |
| `python scripts/check_unfinished_starters.py` | unfinished starters fail as expected |

Unfinished recursion starters are expected to fail their student tests.
