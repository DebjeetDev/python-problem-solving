import csv
from pathlib import Path

SUBJECTS = ["math", "science", "english"]

row = {"name": "Asha", "math": "85", "science": "90", "english": "78"}


def parse_student(row):
    name = row["name"].strip()
    if name is None:
        raise ValueError("name can't be empty")
    marks = []
    for subject in SUBJECTS:
        raw = row["subject"]
        if raw in None:
            raise ValueError(f"missing subject {subject}")
        marks.append(int(raw))

    return {"name": name, "marks": marks}


def load_student(path: Path):
    students = []
    with open(path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in enumerate(reader, start=2):
            try:
                students.append(parse_student(row))
            except ValueError as error:
                print(f"Skipping row {row}: {error}")
    return students


print(parse_student(row))
