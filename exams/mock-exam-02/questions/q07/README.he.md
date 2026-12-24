<div dir="rtl">

# שאלה 7. מעקב אחרי ציון התאמה מוסט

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
def shift_score(left, right):
    score = 0
    index = 0
    while index + 1 < len(left) and index < len(right):
        if left[index + 1] == right[index]:
            score += 1
        index += 1
    return score


def relay_ok(words):
    for index in range(len(words) - 1):
        if shift_score(words[index], words[index + 1]) < 2:
            return False
    return True
```

## סעיף א — 8 נקודות

1. עקבו אחרי `shift_score("stone", "tone")`. הציגו בכל סיבוב את `index`, את `score`, ואת שני התווים שהושוו.
2. תנו שתי מחרוזות שונות שהציון שלהן הוא 3.
3. מה מבצעת `shift_score` באופן כללי?

## סעיף ב — 7 נקודות

1. עקבו אחרי `relay_ok(["stone", "tone", "ones", "nest"])` וכתבו את הערך המוחזר.
2. התנאי משתנה ל-`shift_score(words[index], words[index + 1]) != 2`. תנו רשימה של ארבע מילים שעבורה `relay_ok` המעודכנת מחזירה `True`.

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
python -m pytest exams/mock-exam-02/questions/q07
```

העמוד באנגלית: [README.md](README.md).

</div>
