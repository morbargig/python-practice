<div dir="rtl">

# שאלה 10. מספרים יורדים ברקורסיה

זהו חומר תרגול לא רשמי. זה אינו מבחן מה״ט רשמי.

| | |
| --- | --- |
| שאלה | 10 |
| חלק | ג |
| נקודות | 17 |
| בדיקה | ידנית ואוטומטית |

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

כתבו את סעיפים א ו-ב ב-`answer.md`.

## בדיקה

מתיקיית השורש של המאגר:

```bash
python -m pytest exams/mock-exam-01/questions/q10
```

העמוד באנגלית: [README.md](README.md).

</div>
