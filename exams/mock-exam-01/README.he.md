<div dir="rtl">

# מבחן תרגול בפייתון 01

זהו חומר תרגול לא רשמי. זה אינו מבחן מה״ט רשמי.

English guide: [README.md](README.md)

## 1. שם המבחן

מבחן תרגול בפייתון 01 — אלגוריתמיקה ותכנות.

## 2. מבחן תרגול

השאלות מקוריות. הן בודקות מיומנויות דומות למבחן אלגוריתמיקה ותכנות, בלי להעתיק שאלון רשמי. אין במאגר פתרונות כתובים. שאלה 3 היא שאלון אמריקאי. הבדיקות הציבוריות שלה שומרות את הבחירות הצפויות, והבחירות האלה אינן מוסתרות.

## 3. משך המבחן

270 דקות.

## 4. מבנה החלקים

בשאלון 10 שאלות בשלושה חלקים.

| חלק | שאלות | יש לענות | נקודות לכל שאלה | סכום החלק |
| --- | --- | --- | --- | --- |
| א | 1–4 | בדיוק 3 | 12 | 36 |
| ב | 5–7 | בדיוק 2 | 15 | 30 |
| ג | 8–10 | בדיוק 2 | 17 | 34 |

## 5. כללי בחירת שאלות

בחלק א בוחרים בדיוק 3 שאלות מתוך 1–4.

בחלק ב בוחרים בדיוק 2 שאלות מתוך 5–7.

בחלק ג בוחרים בדיוק 2 שאלות מתוך 8–10.

רושמים את הבחירה כך:

```bash
python exams/mock-exam-01/scripts/select_questions.py --part-a 1 2 4 --part-b 5 6 --part-c 8 10
```

הפקודה כותבת את `exams/mock-exam-01/selection.json`.

שאלה שלא נבחרה אינה נכשלת ואינה נחשבת להגשה חסרה.

## 6. ציון וחלוקת נקודות

הסכום הוא 100 נקודות. לכל שאלה יש סעיפים עם נקודות. הציון של שאלה אינו עולה על הנקודות של אותה שאלה. רק השאלות שנבחרו נכנסות לציון.

## 7. ידע קודם נדרש

המבחן משתמש במחרוזות, במספרים, ברשימות, במעקב, במטריצות, במחלקות וברקורסיה. במאגר פורסמו עד כה יסודות פייתון, בקרת זרימה, הגדרת פונקציות, פרמטרים והחזרה, מחרוזות, רשימות, ורקורסיה. מטריצות מתקדמות ותכנות מונחה עצמים עדיין מתוכננים. כדאי לגשת למבחן רק אחרי שהנושאים המאוחרים האלה נלמדו.

עמודים שימושיים:

- [Parameters and Return](../../practices/03-functions/02-parameters-and-return/README.md)
- [Strings](../../practices/04-data-structures/strings/README.md)
- [Lists](../../practices/04-data-structures/lists/README.md)
- [Data Structures](../../practices/04-data-structures/README.md)
- [Algorithmic Thinking](../../practices/05-algorithmic-thinking/README.md)
- [List Algorithms](../../practices/06-list-algorithms/README.md)
- [Advanced Algorithms](../../practices/07-advanced-algorithms/README.md)
- [Matrices](../../practices/08-matrices/README.md)
- [Object-Oriented Programming](../../practices/10-object-oriented-programming/README.md)
- [Expert Algorithms](../../practices/14-expert-algorithms/README.md)

## 8. איך כותבים תשובות

1. פותחים את תיקיית השאלה.
2. קוראים את `README.he.md` או את `README.md`.
3. כותבים קוד ב-`exercise.py`. שומרים על השמות הנתונים.
4. מוחקים את `raise NotImplementedError` כשכותבים פונקציה או מתודה.
5. כותבים מעקב או הסבר ב-`answer.md` כשהשאלה מבקשת זאת.
6. משאירים את השורה `Answer:`. מחליפים את `Write your explanation here.`
7. בשאלה 3 כותבים שלושה מספרים שלמים ב-`quiz_answers.py`. אין לשנות את הפונקציה הנתונה.

הדפסה והחזרה הן פעולות שונות. אם השאלה מבקשת ערך מוחזר, מחזירים אותו.

## 9. מבנה הקבצים

```text
exams/mock-exam-01/
  README.md
  README.he.md
  exam.json
  PROGRESS.md
  selection.json
  manual-grades.json
  questions/q01 ... q10
  tests/
  scripts/
```

בכל תיקיית שאלה יש `README.md`, `README.he.md`, `exercise.py` ו-`test_exercise.py`. בשאלה עם תשובה כתובה יש גם `answer.md`. בשאלה 3 יש `quiz_answers.py`.

## 10. הרצת שאלה אחת

מתיקיית השורש של המאגר:

```bash
python -m pytest exams/mock-exam-01/questions/q01
```

## 11. הרצת כל הבדיקות

```bash
python -m pytest exams/mock-exam-01/questions
```

בענף ההוראה הקבצים עדיין לא גמורים, ולכן הבדיקות נכשלות. זה המצב הצפוי שם.

## 12. הגשת העבודה

שומרים על שמות הקבצים. בוחרים שאלות. אחר כך מריצים את פקודת הציון. מסלול Git הפשוט הוא הענף `student/answers`, או בקשת משיכה אל הענף הזה.

## 13. איך עובד הציון האוטומטי

```bash
python exams/mock-exam-01/scripts/grade_exam.py
```

הפקודה כותבת:

- `reports/mock-exam-01-report.md`
- `reports/mock-exam-01-report.json`

הסטטוסים הם `UNRESOLVED`, `PASS` ו-`FAIL`. תקלת תשתית אינה סטטוס של תלמיד.

`PASS` אומר שהבדיקות הציבוריות עברו. הוא אינו מוכיח שהסבר כתוב נכון.

נקודות אוטומטיות ניתנות רק כשבדיקות הסעיף עוברות. עצם הגשת קובץ אינה מעניקה ציון מלא.

שאלה 3 היא שאלון אוטומטי. כל סעיף מקבל את נקודותיו רק כשהבחירה באותו סעיף נכונה. הבדיקות הציבוריות שומרות את הבחירות הצפויות. הבחירות האלה אינן מוסתרות.

## 14. איך עובדת הבדיקה הידנית

טבלאות מעקב, הסברים ותשובות סיבוכיות דורשים בדיקה של המורה. pytest בודק רק שהתשובה הכתובה התחילה.

המורה כותב נקודות ב-`manual-grades.json`. דוגמה:

```json
{
  "examId": "mock-exam-01",
  "grades": {
    "q07": {"a": 6, "b": 5}
  }
}
```

אם חסר ציון ידני, הדוח נשאר לא שלם. המערכת אינה ממציאה ציון סופי.

## 15. תקלות נפוצות

- `NotImplementedError` אומר שהקובץ עדיין לא נכתב.
- הודעה על פונקציה חסרה מציינת את שם הפונקציה שצריך להגדיר.
- עצירה בגלל זמן אומרת שהתוכנית לא הסתיימה. פונקציה רקורסיבית חייבת לעצור.
- אם הציון אומר שהבחירה אינה תקינה, בוחרים את מספר השאלות הנדרש בכל חלק.
- מריצים פקודות מתיקיית השורש אחרי הפעלת `.venv`.

## 16. קישורים לנושאי Python Practice

- [יסודות פייתון](../../practices/01-python-basics/README.md)
- [בקרת זרימה](../../practices/02-control-flow/README.md)
- [פונקציות](../../practices/03-functions/README.md)
- [מחרוזות](../../practices/04-data-structures/strings/README.md)
- [רשימות](../../practices/04-data-structures/lists/README.md)
- [מבני נתונים](../../practices/04-data-structures/README.md)
- [חשיבה אלגוריתמית](../../practices/05-algorithmic-thinking/README.md)
- [אלגוריתמים על רשימות](../../practices/06-list-algorithms/README.md)
- [אלגוריתמים מתקדמים](../../practices/07-advanced-algorithms/README.md)
- [מטריצות](../../practices/08-matrices/README.md)
- [תכנות מונחה עצמים](../../practices/10-object-oriented-programming/README.md)
- [אלגוריתמים למומחים](../../practices/14-expert-algorithms/README.md)

## השאלות

1. [תוויות מדף יציבות](questions/q01/README.he.md)
2. [מספרים זוגיים וזוגות סמוכים](questions/q02/README.he.md)
3. [מעקב אחרי בדיקת עמק](questions/q03/README.he.md)
4. [מקומות בסדנאות](questions/q04/README.he.md)
5. [קפיצות חום ביומן מזג אוויר](questions/q05/README.he.md)
6. [תחנות השכרת אופניים](questions/q06/README.he.md)
7. [מעקב אחרי ציון חלון הפוך](questions/q07/README.he.md)
8. [מטריצות בשכבות](questions/q08/README.he.md)
9. [תערוכות במוזיאון](questions/q09/README.he.md)
10. [מספרים יורדים ברקורסיה](questions/q10/README.he.md)

</div>
