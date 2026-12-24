<div dir="rtl">

# שאלה 7. מעקב אחרי ציון חלון הפוך

זהו חומר תרגול לא רשמי. זה אינו מבחן מה״ט רשמי.

| | |
| --- | --- |
| שאלה | 7 |
| חלק | ב |
| נקודות | 15 |
| מטרות למידה | לעקוב אחרי אינדקס במחרוזת. להסביר תבנית התאמה. לנמק שינוי בתנאי. |
| ידע קודם | מחרוזות, רשימות ומעקב |
| בדיקה | ידנית |

הפונקציות הבאות נתונות. אין לשנות אותן.

```python
def window_score(left, right):
    score = 0
    index = 0
    while index < len(left) and index < len(right):
        if left[index] == right[len(right) - 1 - index]:
            score += 1
        index += 1
    return score


def chain_ok(words):
    for index in range(len(words) - 1):
        if window_score(words[index], words[index + 1]) < 2:
            return False
    return True
```

## סעיף א — 8 נקודות

1. עקבו אחרי `window_score("lamp", "metal")`. הציגו בכל סיבוב את `index`, את `score`, ואת שני התווים שהושוו.
2. תנו שתי מחרוזות שונות שהציון שלהן הוא 3.
3. מה מבצעת `window_score` באופן כללי?

## סעיף ב — 7 נקודות

1. עקבו אחרי `chain_ok(["lamp", "metal", "late", "time"])` וכתבו את הערך המוחזר.
2. התנאי משתנה ל-`window_score(words[index], words[index + 1]) != 2`. תנו רשימה של ארבע מילים שעבורה `chain_ok` המעודכנת מחזירה `True`.

כתבו את התשובות ב-`answer.md`.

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
python -m pytest exams/mock-exam-01/questions/q07
```

העמוד באנגלית: [README.md](README.md).

</div>
