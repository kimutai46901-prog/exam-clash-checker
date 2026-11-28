# Exam Timetable Clash Checker

Built for the Technical University of Mombasa hackathon challenge: **"Student services: check an exam timetable for clashes."**

## The problem

When two exams are at overlapping times and the same student sits both, that student cannot attend both. Finding these by eye in a long timetable is slow, and it is easy to miss one.

## What it does

- Reads an exam timetable from a CSV file
- Finds every pair of exams that overlap in time **and** share at least one student
- Explains each clash in plain English: the date, the exam codes, the overlap time, and the students affected
- Shows a friendly message when the file has a problem (empty file, missing column, wrong time format, and more), with the row number

Back-to-back exams are **not** clashes. If one exam ends at 12:30 and the next starts at 12:30, nothing overlaps.

## Screenshots

Clashes found, each explained in plain words:

![Clashes found](screenshots/clashes.png)

A bad file gives a friendly message instead of a crash:

![Friendly error message](screenshots/friendly-error.png)## Made-up data only

All data in this project is made up. There are no real student records.

## How to run

1. Install Python 3.10 or newer
2. Install the requirements:

   ```
   pip install -r requirements.txt
   ```

3. Start the web page:

   ```
   python -m streamlit run app.py
   ```

4. Upload `exams.csv` (included in this repo) and read the results.

You can also run it in the terminal: `python clash_checker.py`

## CSV format

The first row must be these column names:

| Column | Meaning | Example |
|---|---|---|
| code | Exam code | CSC101 |
| date | Date as YYYY-MM-DD | 2026-12-07 |
| start | Start time as HH:MM (24-hour) | 09:00 |
| end | End time as HH:MM (24-hour) | 11:00 |
| students | Student IDs separated by `;` | S001;S002;S003 |

Example:

```
code,date,start,end,students
CSC101,2026-12-07,09:00,11:00,S001;S002;S003
MAT101,2026-12-07,10:00,12:00,S002;S004
```

Result: CSC101 and MAT101 overlap from 10:00 to 11:00, and student S002 sits both.

## Files

- `clash_checker.py`: reads the file, finds clashes, explains them
- `app.py`: the web page (Streamlit)
- `exams.csv`: made-up sample timetable
- `requirements.txt`: libraries needed

## Limits

- It finds clashes. It does not move exams for you.
- For a bad file, it shows the first problem it finds, not all of them.
- It expects dates as YYYY-MM-DD and times as HH:MM.
- It has not been tested with other file encodings.

## Next steps

- Use the Claude API to rewrite each explanation in friendlier words and suggest a fix
- Suggest a free time slot for the exam that has the clash