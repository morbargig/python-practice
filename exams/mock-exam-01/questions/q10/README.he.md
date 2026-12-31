<div dir="rtl">

# שאלה 10. מספרים יורדים ברקורסיה

זהו חומר תרגול לא רשמי. זה אינו מבחן מה״ט רשמי.

| | |
| --- | --- |
| שאלה | 10 |
| חלק | ג |
| נקודות | 17 |
| מטרות למידה | לעקוב אחרי ניתוח מספרים ברקורסיה. לעקוב אחרי עיבוד רשימה ברקורסיה. לכתוב פונקציה רקורסיבית. |
| ידע קודם | רקורסיה, חילוק שלם ורשימות |
| בדיקה | אוטומטית ואוטומטית |

מספר שלם חיובי נקרא **מספר יורד** כאשר יש בו לפחות שתי ספרות, וכל ספרה גדולה ממש מהספרה שמימינה.

הפונקציות הבאות נתונות. אין לשנות אותן.

```python
def digit_gap(num, prev):
    if num == 0:
        return True
    last = num % 10
    if last <= prev:
        return False
    return digit_gap(num // 10, last)


def is_falling(num):
    if num < 10:
        return False
    return digit_gap(num // 10, num % 10)


def first_falling(values, index=0):
    if index == len(values):
        return -1
    if is_falling(values[index]):
        return values[index]
    return first_falling(values, index + 1)
```

## סעיף א — 6 נקודות

1. עקבו אחרי `is_falling(9521)` וכתבו את הערך המוחזר.
2. כתבו את הערך המוחזר של `is_falling(9551)`.
3. מה מבצעת `is_falling(num)` באופן כללי? התייחסו למקרים השונים של `num`.

## סעיף ב — 6 נקודות

נתונה הרשימה `values = [12, 41, 21, 9]`.

1. עקבו אחרי `first_falling(values)` וכתבו את הערך המוחזר. אין צורך לעקוב אחרי `is_falling`.
2. מה מבצעת `first_falling` באופן כללי?

## סעיף ג — 5 נקודות

כתבו את `all_falling`. שמרו על החתימה:

```python
def all_falling(values):
```

החזירו `True` אם כל מספר ב-`values` הוא מספר יורד. אחרת החזירו `False`. רשימה ריקה מחזירה `True`. השתמשו ברקורסיה. אין להשתמש בלולאה ב-`all_falling`. מותר לכתוב שתי פונקציות שעובדות יחד. מותר לקרוא ל-`is_falling`.

בוחרים את תשובות השאלון לסעיפים א ו-ב ב-`answers.json`. משאירים ערך `null` עד שבוחרים.

## צעדים

1. קראו את השאלה.
2. זהו את הקלט.
3. זהו את הפלט הצפוי.
4. תכננו את האלגוריתם.
5. עקבו אחרי האלגוריתם ביד.
6. כתבו את הקוד.
7. בדקו את התוצאה.
8. בדקו את מקרי הקצה.
9. הסבירו את הפתרון.

## בדיקה

מתיקיית השורש של המאגר:

```bash
python -m pytest exams/mock-exam-01/questions/q10
```

העמוד באנגלית: [README.md](README.md).

---

הקודם: [שאלה 9. תערוכות במוזיאון](../q09/README.he.md) · הבא: אין

</div>

## Quiz

### a1

What is the returned value of the first traced call named in part a?

- `A`: True
- `B`: False
- `C`: 9521
- `D`: -1

Choose exactly one option.

### a2

What is the returned value of the second traced call named in part a?

- `A`: True
- `B`: False
- `C`: 9551
- `D`: 1

Choose exactly one option.

### a3

What does is_falling(num) do in general?

- `A`: It returns False for a one-digit number, and otherwise returns True only when each digit is strictly greater than the digit to its right.
- `B`: It returns True for every positive integer.
- `C`: It returns True when the digits are sorted from smallest to largest.
- `D`: It returns the first falling digit.

Choose exactly one option.

### b1

For the list named in part b, what does first_falling return?

- `A`: 12
- `B`: 41
- `C`: 21
- `D`: -1

Choose exactly one option.

### b2

What does first_falling do in general?

- `A`: It returns the first falling number in the list, or -1 if none is falling.
- `B`: It returns the last falling number.
- `C`: It returns True when every number is falling.
- `D`: It returns how many falling numbers the list has.

Choose exactly one option.

## How to answer the quiz

1. Read the supplied Python code.
2. Study each question.
3. Choose the correct answer.
4. Start the quiz and choose the answers in the window.
5. Run the test.
6. Review the feedback.
7. Retry when an answer is incorrect.

Leave a value as `null` until you choose. Use option ids such as `"A"` or `"T"`. A multiple-select answer is a list, such as `["A", "B"]`.

This is unofficial practice. The public tests store the expected choices so they can grade correctness. Those choices are not hidden.

## התחלת השאלון

מתיקיית השורש של המאגר:

```bash
python scripts/run_quiz.py exams/mock-exam-01/questions/q10
```

בחלק מהמחשבים הפקודה היא `python3`.

בוחרים תשובות בחלון.

התשובות נשמרות אוטומטית בקובץ `answers.json`.

אם אי אפשר לפתוח חלון, אותה פקודה משתמשת במסוף.

אין לערוך את `answers.json` ביד.

## בדיקת התשובות

מתיקיית השורש של המאגר:

```bash
python -m pytest exams/mock-exam-01/questions/q10
```
