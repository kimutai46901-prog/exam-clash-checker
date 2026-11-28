import csv
from datetime import datetime
from itertools import combinations

REQUIRED_COLUMNS = ["code", "date", "start", "end", "students"]


class TimetableError(Exception):
    """A problem with the timetable file that a person can fix."""


def clean(value):
    """Return the text without extra spaces. A missing cell becomes an empty string."""
    return (value or "").strip()


def to_datetime(date, time):
    """Turn '2026-12-07' and '09:00' into a datetime object we can compare."""
    return datetime.strptime(f"{date} {time}", "%Y-%m-%d %H:%M")


def check_exam(exam, row_number):
    """Raise a TimetableError if one exam row has a problem a person can fix."""
    if not exam["code"]:
        raise TimetableError(f"Row {row_number}: the exam code is empty.")
    if not exam["students"]:
        raise TimetableError(f"Row {row_number} ({exam['code']}): no students are listed.")
    try:
        start = to_datetime(exam["date"], exam["start"])
        end = to_datetime(exam["date"], exam["end"])
    except ValueError:
        raise TimetableError(
            f"Row {row_number} ({exam['code']}): the date or time is not in the right format. "
            f"Use YYYY-MM-DD for the date and HH:MM for the time, for example 2026-12-07 and 09:00. "
            f"Found date '{exam['date']}', start '{exam['start']}', end '{exam['end']}'."
        )
    if end <= start:
        raise TimetableError(
            f"Row {row_number} ({exam['code']}): the end time must be after the start time."
        )


def read_exams(file):
    """Read exams from an open CSV file and return a list of exam dictionaries."""
    reader = csv.DictReader(file)

    if reader.fieldnames is None:
        raise TimetableError(
            "The file is empty. Upload a CSV file with a header row and at least one exam."
        )

    reader.fieldnames = [name.strip() for name in reader.fieldnames]
    missing = [name for name in REQUIRED_COLUMNS if name not in reader.fieldnames]
    if missing:
        raise TimetableError(
            f"Missing column(s): {', '.join(missing)}. "
            f"The first row must be: {','.join(REQUIRED_COLUMNS)}"
        )

    exams = []
    for row_number, row in enumerate(reader, start=2):
        students = [s.strip() for s in clean(row["students"]).split(";") if s.strip()]
        exam = {
            "code": clean(row["code"]),
            "date": clean(row["date"]),
            "start": clean(row["start"]),
            "end": clean(row["end"]),
            "students": students,
        }
        check_exam(exam, row_number)
        exams.append(exam)

    if not exams:
        raise TimetableError("The file has no exams. Add at least one exam row under the header.")
    return exams


def load_exams(path):
    """Open a CSV file by its path and read the exams from it."""
    with open(path, newline="", encoding="utf-8-sig") as file:
        return read_exams(file)


def exams_overlap(exam_a, exam_b):
    """Return True if two exams overlap in time."""
    start_a = to_datetime(exam_a["date"], exam_a["start"])
    end_a = to_datetime(exam_a["date"], exam_a["end"])
    start_b = to_datetime(exam_b["date"], exam_b["start"])
    end_b = to_datetime(exam_b["date"], exam_b["end"])
    return start_a < end_b and start_b < end_a


def find_clashes(exams):
    """Return a list of clashes, with the details needed to explain each one."""
    clashes = []
    for exam_a, exam_b in combinations(exams, 2):
        if exams_overlap(exam_a, exam_b):
            shared = set(exam_a["students"]) & set(exam_b["students"])
            if shared:
                start_a = to_datetime(exam_a["date"], exam_a["start"])
                end_a = to_datetime(exam_a["date"], exam_a["end"])
                start_b = to_datetime(exam_b["date"], exam_b["start"])
                end_b = to_datetime(exam_b["date"], exam_b["end"])
                overlap_start = max(start_a, start_b)
                overlap_end = min(end_a, end_b)
                clashes.append({
                    "exam_a": exam_a["code"],
                    "exam_b": exam_b["code"],
                    "students": sorted(shared),
                    "date": exam_a["date"],
                    "times_a": f"{exam_a['start']}-{exam_a['end']}",
                    "times_b": f"{exam_b['start']}-{exam_b['end']}",
                    "overlap_start": overlap_start.strftime("%H:%M"),
                    "overlap_end": overlap_end.strftime("%H:%M"),
                    "overlap_minutes": int((overlap_end - overlap_start).total_seconds() // 60),
                })
    return clashes


def explain_clash(clash):
    """Turn one clash into a plain sentence a student or staff member can read."""
    count = len(clash["students"])
    if count == 1:
        who = f"1 student sits both exams: {clash['students'][0]}."
    else:
        who = f"{count} students sit both exams: {', '.join(clash['students'])}."
    return (
        f"On {clash['date']}, {clash['exam_a']} ({clash['times_a']}) and "
        f"{clash['exam_b']} ({clash['times_b']}) overlap from "
        f"{clash['overlap_start']} to {clash['overlap_end']} "
        f"({clash['overlap_minutes']} minutes). {who}"
    )


if __name__ == "__main__":
    try:
        exams = load_exams("exams.csv")
    except TimetableError as error:
        print(f"Problem with the timetable file: {error}")
        raise SystemExit(1)
    clashes = find_clashes(exams)
    if not clashes:
        print("No clashes found.")
    for c in clashes:
        print(f"CLASH: {explain_clash(c)}")