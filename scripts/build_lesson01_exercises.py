"""Create the ten Lesson 01 exercise folders.

This replaces exercise.py, README.md, and test_exercise.py.
Do not run it after a student has written code.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LESSON = ROOT / "practices" / "lesson-01"

EXERCISES = [
    {
        "n": "01",
        "slug": "print-a-message",
        "id": "py.l01.e01",
        "title": "Print a Message",
        "difficulty": "Beginner",
        "objectives": "Use print() to show one exact line.",
        "prerequisites": "None. Start here.",
        "task": "Print this line: Hello, Python",
        "input": "This program reads no input.",
        "output": "Print one line. The line is Hello, Python",
        "examples": [
            ("No input", "Hello, Python"),
            ("No input again. The program always prints the same line.", "Hello, Python"),
        ],
        "restrictions": [
            "Use print().",
            "Do not call input().",
            "Do not import a library.",
        ],
        "edges": [
            "The comma and the capital letters must match.",
            "Do not print a second line.",
        ],
        "hints": [
            "print writes one line and then moves to the next line.",
            "The text must be inside quotes.",
        ],
        "tests": [
            ("test_prints_the_message", "", "Hello, Python\n"),
            ("test_prints_only_that_line", "", "Hello, Python\n"),
        ],
    },
    {
        "n": "02",
        "slug": "read-and-print-a-name",
        "id": "py.l01.e02",
        "title": "Read and Print a Name",
        "difficulty": "Beginner",
        "objectives": "Read one string with input() and print it in a sentence.",
        "prerequisites": "py.l01.e01",
        "task": "Read one name from one line. Print Hello, and then the name. Put a comma and one space after Hello.",
        "input": "One line. The line is the name. The name has no extra spaces.",
        "output": "One line in this form: Hello, Ada",
        "examples": [
            ("Ada", "Hello, Ada"),
            ("Noa", "Hello, Noa"),
        ],
        "restrictions": [
            "Call input() with no message inside the parentheses.",
            "Do not convert the name to a number.",
            "Do not import a library.",
        ],
        "edges": [
            "A name can be one letter, such as A. The output is Hello, A",
            "Keep the comma and the space.",
        ],
        "hints": [
            "input() gives you a string.",
            "You can join two strings with +.",
        ],
        "tests": [
            ("test_ada", "Ada\n", "Hello, Ada\n"),
            ("test_noa", "Noa\n", "Hello, Noa\n"),
            ("test_one_letter", "A\n", "Hello, A\n"),
        ],
    },
    {
        "n": "03",
        "slug": "add-two-numbers",
        "id": "py.l01.e03",
        "title": "Add Two Numbers",
        "difficulty": "Easy",
        "objectives": "Convert input to integers and add the values.",
        "prerequisites": "py.l01.e02",
        "task": "Read two integers. Each integer is on its own line. Print their sum.",
        "input": "Line 1 is the first integer. Line 2 is the second integer. A value may be negative or zero.",
        "output": "Print the sum as one integer.",
        "examples": [
            ("8\n3", "11"),
            ("-2\n5", "3"),
        ],
        "restrictions": [
            "Use int() on each line from input().",
            "Do not use a list.",
            "Do not use a loop.",
            "Do not use sum().",
        ],
        "edges": [
            "0 and 0. The sum is 0.",
            "-4 and -6. The sum is -10.",
        ],
        "hints": [
            "input() returns a string. int() turns that string into an integer.",
            "The string \"8\" plus the string \"3\" is \"83\". The integer 8 plus the integer 3 is 11.",
        ],
        "tests": [
            ("test_positive", "8\n3\n", "11\n"),
            ("test_negative_and_positive", "-2\n5\n", "3\n"),
            ("test_zeros", "0\n0\n", "0\n"),
            ("test_two_negatives", "-4\n-6\n", "-10\n"),
        ],
    },
    {
        "n": "04",
        "slug": "age-next-year",
        "id": "py.l01.e04",
        "title": "Calculate Age Next Year",
        "difficulty": "Easy",
        "objectives": "Read one integer and add 1.",
        "prerequisites": "py.l01.e03",
        "task": "Read one age. The age is a whole number and is not negative. Print the age next year.",
        "input": "One line. The line is the age.",
        "output": "Print one integer. It is the age plus 1.",
        "examples": [
            ("17", "18"),
            ("0", "1"),
        ],
        "restrictions": [
            "Use int().",
            "Do not use a list or a loop.",
        ],
        "edges": [
            "Age 0 is valid. Next year is 1.",
            "Age 64. Next year is 65.",
        ],
        "hints": [
            "Next year means add 1.",
        ],
        "tests": [
            ("test_seventeen", "17\n", "18\n"),
            ("test_zero", "0\n", "1\n"),
            ("test_sixty_four", "64\n", "65\n"),
        ],
    },
    {
        "n": "05",
        "slug": "rectangle-area",
        "id": "py.l01.e05",
        "title": "Calculate Rectangle Area",
        "difficulty": "Intermediate",
        "objectives": "Multiply two integers from input.",
        "prerequisites": "py.l01.e03",
        "task": "Read the length and the width of a rectangle. Both are whole numbers and are not negative. Print the area.",
        "input": "Line 1 is the length. Line 2 is the width.",
        "output": "Print one integer. The area is length times width.",
        "examples": [
            ("4\n6", "24"),
            ("7\n1", "7"),
        ],
        "restrictions": [
            "Use * for multiplication.",
            "Do not use a list or a loop.",
        ],
        "edges": [
            "A side can be 0. The area is then 0.",
        ],
        "hints": [
            "Area means length times width.",
        ],
        "tests": [
            ("test_four_by_six", "4\n6\n", "24\n"),
            ("test_seven_by_one", "7\n1\n", "7\n"),
            ("test_zero_side", "0\n5\n", "0\n"),
        ],
    },
    {
        "n": "06",
        "slug": "minutes-to-seconds",
        "id": "py.l01.e06",
        "title": "Convert Minutes to Seconds",
        "difficulty": "Intermediate",
        "objectives": "Multiply a time amount by 60.",
        "prerequisites": "py.l01.e05",
        "task": "Read a number of minutes. The number is a whole number and is not negative. Print the same time in seconds.",
        "input": "One line. The line is the number of minutes.",
        "output": "Print one integer. It is the number of seconds.",
        "examples": [
            ("2", "120"),
            ("0", "0"),
        ],
        "restrictions": [
            "One minute is 60 seconds.",
            "Do not use a loop.",
            "Do not import a time library.",
        ],
        "edges": [
            "0 minutes is 0 seconds.",
            "90 minutes is 5400 seconds.",
        ],
        "hints": [
            "Multiply the minutes by 60.",
        ],
        "tests": [
            ("test_two_minutes", "2\n", "120\n"),
            ("test_zero_minutes", "0\n", "0\n"),
            ("test_ninety_minutes", "90\n", "5400\n"),
        ],
    },
    {
        "n": "07",
        "slug": "seconds-to-hours",
        "id": "py.l01.e07",
        "title": "Convert Seconds to Hours, Minutes and Seconds",
        "difficulty": "Exam Level",
        "objectives": "Use // and % to split one amount into larger units.",
        "prerequisites": "py.l01.e06 and the study guide section on // and %.",
        "task": "Read a number of seconds. The number is a whole number and is not negative. Print the same time as hours, minutes, and seconds.",
        "input": "One line. The line is the total number of seconds.",
        "output": "Print three integers on one line. Separate them with one space. The order is hours, then minutes, then seconds. Minutes and seconds are from 0 to 59.",
        "examples": [
            ("0", "0 0 0"),
            ("3723", "1 2 3"),
        ],
        "restrictions": [
            "One hour is 3600 seconds. One minute is 60 seconds.",
            "// divides and keeps the whole number of groups.",
            "% keeps what is left.",
            "Do not use a loop.",
            "Do not import a time library.",
        ],
        "edges": [
            "Less than one minute, such as 59. The result is 0 0 59.",
            "An exact hour, such as 3600. The result is 1 0 0.",
        ],
        "hints": [
            "First find how many whole hours fit into the seconds.",
            "Use the leftover seconds to find the minutes.",
            "The last leftover is the seconds that remain.",
        ],
        "tests": [
            ("test_zero", "0\n", "0 0 0\n"),
            ("test_example", "3723\n", "1 2 3\n"),
            ("test_under_one_minute", "59\n", "0 0 59\n"),
            ("test_exact_hour", "3600\n", "1 0 0\n"),
        ],
    },
    {
        "n": "08",
        "slug": "shopping-bill",
        "id": "py.l01.e08",
        "title": "Calculate a Shopping Bill",
        "difficulty": "Exam Level",
        "objectives": "Multiply each price by its quantity, then add the two costs.",
        "prerequisites": "py.l01.e05",
        "task": "A shopper buys two items. Read the price and the quantity of each item. Print the total cost.",
        "input": "Four lines. Line 1 is the price of item 1. Line 2 is the quantity of item 1. Line 3 is the price of item 2. Line 4 is the quantity of item 2. Every value is a whole number and is not negative.",
        "output": "Print one integer. It is the total cost.",
        "examples": [
            ("10\n2\n3\n4", "32"),
            ("5\n0\n4\n1", "4"),
        ],
        "restrictions": [
            "Cost of one item is price times quantity.",
            "Do not use a list or a loop.",
            "Do not use sum().",
        ],
        "edges": [
            "A quantity can be 0. That item adds 0 to the bill.",
            "A price can be 0.",
        ],
        "hints": [
            "Find the cost of item 1.",
            "Find the cost of item 2.",
            "Add those two costs.",
        ],
        "tests": [
            ("test_two_items", "10\n2\n3\n4\n", "32\n"),
            ("test_zero_quantity", "5\n0\n4\n1\n", "4\n"),
            ("test_zero_prices", "0\n3\n0\n8\n", "0\n"),
        ],
    },
    {
        "n": "09",
        "slug": "calculate-an-average",
        "id": "py.l01.e09",
        "title": "Calculate an Average",
        "difficulty": "Challenge",
        "objectives": "Add three integers, divide by 3, and print a float with two decimal places.",
        "prerequisites": "py.l01.e03 and the study guide section on float values.",
        "task": "Read three integers. Each integer is on its own line. A value may be negative or zero. Print their average with two digits after the decimal point.",
        "input": "Three lines. Each line is one integer.",
        "output": "Print one number with two digits after the decimal point. 20 is printed as 20.00. Use this print form: print(f\"{average:.2f}\")",
        "examples": [
            ("10\n20\n30", "20.00"),
            ("1\n1\n2", "1.33"),
        ],
        "restrictions": [
            "The average is the sum of the three values divided by 3.",
            "Use / for the division.",
            "Do not use sum().",
            "Do not use a list or a loop.",
            "There are always three values. Do not read a fourth line.",
        ],
        "edges": [
            "Three equal values, such as 1, 2, and 3. The average is 2.00.",
            "A negative value can appear. -3, 0, and 3 have the average 0.00.",
        ],
        "hints": [
            "Add the three numbers first.",
            "Then divide by 3 with /.",
            "/ can produce a float. A float can have a fraction.",
        ],
        "tests": [
            ("test_whole_average", "10\n20\n30\n", "20.00\n"),
            ("test_one_third", "1\n1\n2\n", "1.33\n"),
            ("test_two", "1\n2\n3\n", "2.00\n"),
            ("test_negatives_balance", "-3\n0\n3\n", "0.00\n"),
        ],
    },
    {
        "n": "10",
        "slug": "change-in-coins",
        "id": "py.l01.e10",
        "title": "Calculate Change Using Coins",
        "difficulty": "Challenge",
        "objectives": "Subtract, then split the change into coins of 10, 5, and 1.",
        "prerequisites": "py.l01.e07",
        "task": "Read a price and a payment. Both are whole numbers and are not negative. The payment is greater than or equal to the price. Print how many coins of 10, of 5, and of 1 make the change. Use as many coins of 10 as possible. Then use as many coins of 5 as possible. The rest is coins of 1.",
        "input": "Line 1 is the price. Line 2 is the payment.",
        "output": "Print three lines. Line 1 is the number of coins of 10. Line 2 is the number of coins of 5. Line 3 is the number of coins of 1.",
        "examples": [
            ("24\n50", "2\n1\n1"),
            ("30\n30", "0\n0\n0"),
        ],
        "restrictions": [
            "Change is payment minus price.",
            "Use // and %.",
            "Do not use a loop.",
            "Do not use a list.",
        ],
        "edges": [
            "Change 0. Print 0, then 0, then 0.",
            "Change less than 5, such as 4. The result is 0, 0, and 4.",
            "Change less than 10 but not less than 5, such as 8. The result is 0, 1, and 3.",
        ],
        "hints": [
            "Find the change first.",
            "The same // and % steps from the seconds exercise work here.",
            "The group sizes are 10 and then 5, not 3600 and 60.",
        ],
        "tests": [
            ("test_change_26", "24\n50\n", "2\n1\n1\n"),
            ("test_no_change", "30\n30\n", "0\n0\n0\n"),
            ("test_change_4", "0\n4\n", "0\n0\n4\n"),
            ("test_change_19", "1\n20\n", "1\n1\n4\n"),
            ("test_change_8", "2\n10\n", "0\n1\n3\n"),
        ],
    },
]


def starter(exercise_id):
    return f'''# Exercise: {exercise_id}
# Write your program inside main.
# Print the result. Do not return it.


def main():
    raise NotImplementedError


if __name__ == "__main__":
    main()
'''


def readme(item):
    examples = []
    for index, (given, result) in enumerate(item["examples"], start=1):
        examples.append(
            f"### Example {index}\n\nInput:\n\n```text\n{given}\n```\n\nOutput:\n\n```text\n{result}\n```\n"
        )
    restrictions = "\n".join(f"- {line}" for line in item["restrictions"])
    edges = "\n".join(f"- {line}" for line in item["edges"])
    hints = "\n".join(f"- {line}" for line in item["hints"])
    body = "\n".join(examples)
    return f"""# {item["n"]} — {item["title"]}

| | |
| --- | --- |
| Exercise ID | `{item["id"]}` |
| Difficulty | {item["difficulty"]} |
| Learning objective | {item["objectives"]} |
| Prerequisites | {item["prerequisites"]} |

## Task

{item["task"]}

## Input

{item["input"]}

Call `input()` with no message inside the parentheses.

## Output

{item["output"]}

Print only the result.

## Examples

{body}
## Restrictions

{restrictions}

## Edge cases

{edges}

## Steps

1. Read the task.
2. Name the input.
3. Name the output.
4. Write the steps in words before you write code.
5. Write the code inside `main`.
6. Run the examples.
7. Check the edge cases.

## Hints

{hints}

## Starter

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
pytest practices/lesson-01/{item["n"]}-{item["slug"]}
```

The study guide is [study-guide.md](../../../curriculum/modules/py.l01-variables-io/study-guide.md).
"""


def test_file(item):
    lines = [
        "from pathlib import Path",
        "",
        "from tests.support import run_program",
        "",
        "EXERCISE = Path(__file__).resolve().parent",
        "",
    ]
    for name, stdin, expected in item["tests"]:
        lines.append(f"def {name}():")
        lines.append(f"    assert run_program(EXERCISE, {stdin!r}) == {expected!r}")
        lines.append("")
    return "\n".join(lines)


def main():
    LESSON.mkdir(parents=True, exist_ok=True)
    rows = []
    for item in EXERCISES:
        folder = LESSON / f"{item['n']}-{item['slug']}"
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "exercise.py").write_text(starter(item["id"]), encoding="utf-8")
        (folder / "README.md").write_text(readme(item), encoding="utf-8")
        (folder / "test_exercise.py").write_text(test_file(item), encoding="utf-8")
        rows.append(item)
    print(f"Wrote {len(rows)} exercises")


if __name__ == "__main__":
    main()
