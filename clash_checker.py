import csv
from datetime import datetime
from itertools import combinations


def read_exams(file):
    """Read exams from an open CSV file and return a list of exam dictionaries."""
    exams = []
    reader = csv.DictReader(file)
    for row in reader:
        students = [s.strip() for s in row["students"].split(";") if s.strip()]
        exams.append({
            "code": row["code"].strip(),
            "date": row["date"].strip(),
            "start": row["start"].strip(),
            "end": row["end"].strip(),
            "students": students,
        })
    return exams


def load_exams(path):
    """Open a CSV file by its path and read the exams from it."""
    with open(path, newline="", encoding="utf-8-sig") as file:
        return read_exams(file)


def to_datetime(date, time):
    """Turn '2026-12-07' and '09:00' into a datetime object we can compare."""
    return datetime.strptime(f"{date} {time}", "%Y-%m-%d %H:%M")


def exams_overlap(exam_a, exam_b):
    """Return True if two exams overlap in time."""
    start_a = to_datetime(exam_a["date"], exam_a["start"])
    end_a = to_datetime(exam_a["date"], exam_a["end"])
    start_b = to_datetime(exam_b["date"], exam_b["start"])
    end_b = to_datetime(exam_b["date"], exam_b["end"])
    return start_a < end_b and start_b < end_a


def find_clashes(exams):
    """Return a list of clashes. Each clash = two exams + the students in both."""
    clashes = []
    for exam_a, exam_b in combinations(exams, 2):
        if exams_overlap(exam_a, exam_b):
            shared = set(exam_a["students"]) & set(exam_b["students"])
            if shared:
                clashes.append({
                    "exam_a": exam_a["code"],
                    "exam_b": exam_b["code"],
                    "students": sorted(shared),
                })
    return clashes


if __name__ == "__main__":
    exams = load_exams("exams.csv")
    clashes = find_clashes(exams)
    if not clashes:
        print("No clashes found.")
    for c in clashes:
        print(f"CLASH: {c['exam_a']} and {c['exam_b']} -> students {', '.join(c['students'])}")