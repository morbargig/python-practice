<div dir="rtl">

# שאלה 3. מעקב אחרי בדיקת גל

זהו חומר תרגול לא רשמי. זה אינו מבחן מה״ט רשמי.

| | |
| --- | --- |
| שאלה | 3 |
| חלק | א |
| נקודות | 12 |
| בדיקה | ידנית |

הפונקציה הבאה נתונה. אין לשנות אותה.

```python
def is_wave(values):
    n = len(values)
    if n < 3:
        return False
    index = 1
    up = values[1] > values[0]
    while index < n:
        if up:
            if values[index] <= values[index - 1]:
                return False
        else:
            if values[index] >= values[index - 1]:
                return False
        up = not up
        index += 1
    return True
```

## סעיף א — 6 נקודות

נתונה הרשימה `values = [4, 7, 3, 8, 2, 6]`.

1. עקבו בעזרת טבלת מעקב אחרי `is_wave(values)`. הציגו את `n`, את `index`, את `up`, ואת הערך המוחזר.
2. כתבו את הערך המוחזר.
3. האם סדר אחר של אותם מספרים יכול לגרום ל-`is_wave` להחזיר ערך אחר? הסבירו.

## סעיף ב — 3 נקודות

מה מבצעת `is_wave` באופן כללי?

## סעיף ג — 3 נקודות

תלמיד טוען: אם `is_wave` מחזירה `True`, אז הערך הראשון תמיד קטן מהערך האחרון.

קבעו אם הטענה נכונה. הסבירו. תנו דוגמה אם צריך.

## פלט

כתבו את התשובות ב-`answer.md`. pytest בודק רק שהמציין הוחלף. המורה בודק את המילים.

## הגבלות

- אין לשנות את `is_wave`.
- השאירו את השורה `Answer:` בקובץ `answer.md`.

## בדיקה

מתיקיית השורש של המאגר:

```bash
python -m pytest exams/mock-exam-02/questions/q03
```

העמוד באנגלית: [README.md](README.md).

</div>
