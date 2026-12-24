<div dir="rtl">

# שאלה 6. תחנות השכרת אופניים

זהו חומר תרגול לא רשמי. זה אינו מבחן מה״ט רשמי.

| | |
| --- | --- |
| שאלה | 6 |
| חלק | ב |
| נקודות | 15 |
| בדיקה | אוטומטית |

`Rental` שומרת:

- `rider` — מחרוזת
- `hours` — מספר עשרוני
- `bike_kind` — `'C'` עירוני, `'E'` חשמלי, או `'K'` ילדים

`Station` שומרת `station_id`, `district`, ורשימה `rentals`. הבנאי של `Station` נתון.

## סעיף א — 3 נקודות

כתבו את הבנאי של `Rental`. שמרו על החתימה:

```python
def __init__(self, rider, hours, bike_kind):
```

- אם `hours` אינו גדול מ-0, שמרו `1.0`.
- אם `bike_kind` אינו `'C'`, `'E'` או `'K'`, שמרו `'C'`.
- שמרו את `rider` כפי שהתקבל.

## סעיף ב — 6 נקודות

כתבו את `hours_for_kind` במחלקה `Station`. שמרו על החתימה:

```python
def hours_for_kind(self, kind):
```

החזירו את סכום השעות של השכרות שבהן `bike_kind` הוא `kind`. אם אין כאלה, החזירו `0`.

## סעיף ג — 6 נקודות

כתבו את `print_busiest_district`. שמרו על החתימה:

```python
def print_busiest_district(stations, kind):
```

הדפיסו את המחוז של התחנה עם סכום השעות הגבוה ביותר עבור `kind`. הניחו שכל מחוז מופיע לכל היותר פעם אחת. הניחו שהרשימה אינה ריקה. הניחו שלתחנה אחת יש סכום גבוה ממש.

## בדיקה

מתיקיית השורש של המאגר:

```bash
python -m pytest exams/mock-exam-01/questions/q06
```

העמוד באנגלית: [README.md](README.md).

</div>
