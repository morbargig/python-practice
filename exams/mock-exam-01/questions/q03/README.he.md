<div dir="rtl">

# שאלה 3. מעקב אחרי בדיקת עמק

זהו חומר תרגול לא רשמי. זה אינו מבחן מה״ט רשמי.

| | |
| --- | --- |
| שאלה | 3 |
| חלק | א |
| נקודות | 12 |
| בדיקה | ידנית |

הפונקציה הבאה נתונה. אין לשנות אותה.

```python
def is_valley(values):
    n = len(values)
    if n < 3:
        return False
    index = 0
    while index + 1 < n and values[index] > values[index + 1]:
        index += 1
    if index == 0 or index == n - 1:
        return False
    while index + 1 < n and values[index] < values[index + 1]:
        index += 1
    return index == n - 1
```

## סעיף א — 6 נקודות

נתונה הרשימה `values = [9, 6, 3, 4, 8, 8]`.

1. עקבו בעזרת טבלת מעקב אחרי `is_valley(values)`. הציגו את `n`, את `index`, ואת הערך המוחזר.
2. כתבו את הערך המוחזר.
3. האם סדר אחר של אותם מספרים יכול לגרום ל-`is_valley` להחזיר ערך אחר? הסבירו.

## סעיף ב — 3 נקודות

מה מבצעת `is_valley` באופן כללי?

## סעיף ג — 3 נקודות

תלמיד טוען: אם `is_valley` מחזירה `True`, אז כל זוג איברים סמוכים שונה.

קבעו אם הטענה נכונה. הסבירו. תנו דוגמה אם צריך.

## פלט

כתבו את התשובות ב-`answer.md`. pytest בודק רק שהמציין הוחלף. המורה בודק את המילים.

## הגבלות

- אין לשנות את `is_valley`.
- השאירו את השורה `Answer:` בקובץ `answer.md`.

## בדיקה

מתיקיית השורש של המאגר:

```bash
python -m pytest exams/mock-exam-01/questions/q03
```

העמוד באנגלית: [README.md](README.md).

</div>
