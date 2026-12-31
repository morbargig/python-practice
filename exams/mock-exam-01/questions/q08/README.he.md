<div dir="rtl">

# שאלה 8. מטריצות בשכבות

זהו חומר תרגול לא רשמי. זה אינו מבחן מה״ט רשמי.

| | |
| --- | --- |
| שאלה | 8 |
| חלק | ג |
| נקודות | 17 |
| מטרות למידה | לבקר בתאי גבול ובתאים פנימיים. להסביר סיבוכיות זמן. למלא מטריצה כך שתנאי יתקיים. |
| ידע קודם | מטריצות, לולאות מקוננות וסיבוכיות |
| בדיקה | אוטומטית |

למטריצה יש לפחות 3 שורות ו-3 עמודות.

**תא שפה** נמצא בשורה הראשונה, בשורה האחרונה, בעמודה הראשונה או בעמודה האחרונה.

**תא פנימי** הוא כל תא אחר.

מטריצה נקראת **בשכבות** כאשר כל ערך פנימי גדול מכל ערך שפה או שווה לו.

## סעיף א — 8 נקודות

כתבו את `is_layered`. שמרו על החתימה:

```python
def is_layered(matrix):
```

החזירו `True` אם המטריצה בשכבות. אחרת החזירו `False`.

## סעיף ב — 3 נקודות

מה סיבוכיות זמן הריצה של `is_layered`? הסבירו. בוחרים את תשובת השאלון ב-`answers.json`. משאירים ערך `null` עד שבוחרים.

## סעיף ג — 6 נקודות

כתבו את `fill_layered`. שמרו על החתימה:

```python
def fill_layered(matrix, low, high):
```

שנו את `matrix` במקום. מלאו כל תא במספר שלם מ-`low` עד `high`, כולל, כך שהמטריצה תהיה בשכבות. בטווח יש לפחות שני ערכים שונים. אל תסתמכו על מזל. המילוי חייב להבטיח את תנאי השכבות. מותר להשתמש ב-`random`.

## הגבלות

- הניחו שיש לפחות 3 שורות ו-3 עמודות.
- שמרו על שמות הפונקציות.
- ערכים ש-`fill_layered` כותבת חייבים להישאר בין `low` ל-`high`, כולל.

## מקרי קצה

- מטריצה 3 על 3.
- ערכי שפה וערכים פנימיים שווים.
- תא פנימי אחד קטן מערך שפה.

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
python -m pytest exams/mock-exam-01/questions/q08
```

העמוד באנגלית: [README.md](README.md).

---

הקודם: [שאלה 7. מעקב אחרי ציון חלון הפוך](../q07/README.he.md) · הבא: [שאלה 9. תערוכות במוזיאון](../q09/README.he.md)

</div>

## Quiz

### b1

What is the time complexity of is_layered for a matrix with r rows and c columns?

- `A`: O(r * c), because each cell can be visited
- `B`: O(r + c), because only the boundary is visited
- `C`: O(1), because the function checks one interior cell
- `D`: O(r * c * c), because every interior cell is compared with every other interior cell

Choose exactly one option.

### b2

A correct is_layered check may need to visit every boundary cell and every interior cell.

- `T`: True
- `F`: False

Choose `T` or `F`.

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
python scripts/run_quiz.py exams/mock-exam-01/questions/q08
```

בחלק מהמחשבים הפקודה היא `python3`.

בוחרים תשובות בחלון.

התשובות נשמרות אוטומטית בקובץ `answers.json`.

אם אי אפשר לפתוח חלון, אותה פקודה משתמשת במסוף.

אין לערוך את `answers.json` ביד.

## בדיקת התשובות

מתיקיית השורש של המאגר:

```bash
python -m pytest exams/mock-exam-01/questions/q08
```
