<div dir="rtl">

# שאלה 10. מספרי צעד ברקורסיה

זהו חומר תרגול לא רשמי. זה אינו מבחן מה״ט רשמי.

| | |
| --- | --- |
| שאלה | 10 |
| חלק | ג |
| נקודות | 17 |
| בדיקה | ידנית ואוטומטית |

מספר שלם חיובי נקרא **מספר צעד** כאשר יש בו לפחות שתי ספרות, וכל זוג ספרות סמוכות נבדל בדיוק ב-1.

הפונקציות הבאות נתונות. אין לשנות אותן.

```python
def digit_step(num, prev):
    if num == 0:
        return True
    last = num % 10
    gap = last - prev
    if gap != 1 and gap != -1:
        return False
    return digit_step(num // 10, last)


def is_step(num):
    if num < 10:
        return False
    return digit_step(num // 10, num % 10)


def first_step(values, index=0):
    if index == len(values):
        return -1
    if is_step(values[index]):
        return values[index]
    return first_step(values, index + 1)
```

## סעיף א — 6 נקודות

1. עקבו אחרי `is_step(2321)` וכתבו את הערך המוחזר.
2. כתבו את הערך המוחזר של `is_step(2324)`.
3. מה מבצעת `is_step(num)` באופן כללי? התייחסו למקרים השונים של `num`.

## סעיף ב — 6 נקודות

נתונה הרשימה `values = [14, 45, 23, 8]`.

1. עקבו אחרי `first_step(values)` וכתבו את הערך המוחזר. אין צורך לעקוב אחרי `is_step`.
2. מה מבצעת `first_step` באופן כללי?

## סעיף ג — 5 נקודות

כתבו את `all_step`. שמרו על החתימה:

```python
def all_step(values):
```

החזירו `True` אם כל מספר ב-`values` הוא מספר צעד. אחרת החזירו `False`. רשימה ריקה מחזירה `True`. השתמשו ברקורסיה. אין להשתמש בלולאה ב-`all_step`. מותר לכתוב שתי פונקציות שעובדות יחד. מותר לקרוא ל-`is_step`.

כתבו את סעיפים א ו-ב ב-`answer.md`.

## בדיקה

מתיקיית השורש של המאגר:

```bash
python -m pytest exams/mock-exam-02/questions/q10
```

העמוד באנגלית: [README.md](README.md).

</div>
