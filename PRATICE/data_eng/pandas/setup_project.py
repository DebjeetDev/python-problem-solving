#!/usr/bin/env python3
"""Create missing Pandas practice folders and starter files without overwriting work."""

import csv
import re
from collections import OrderedDict
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def slug(value):
    return re.sub(r"[^a-z0-9]+", "_", value.lower()).strip("_") or "question"


def section_folder(section):
    number = int(re.match(r"^(\d+)", section).group(1))
    name = re.sub(r"^\d+\.\s*", "", section)
    return f"{number:02d}_{slug(name)}"


def md_cell(value):
    return str(value).replace("|", "\\|").replace("\n", " ")


def starter_file(row):
    title = row["Title"].replace('"""', "'''")
    description = row["Description"].replace('"""', "'''").replace("\n", " ")
    link = row["Question Link"]
    return f'''"""{title}.

Section: {row["Section"]}
Question #: {row["Question #"]}
Description: {description}
Difficulty: {row.get("Difficulty", "")}
Link: {link}
Source: {row.get("Source", "")}
"""

import pandas as pd

# TODO: Write your solution here.


if __name__ == "__main__":
    # TODO: Add example tests here.
    pass
'''


def questions_markdown(section, items):
    lines = [
        f"# {section}",
        "",
        f"**Questions:** {len(items)}",
        "",
        "Add your Python solution files in this folder.",
        "",
        "| Question # | Title | Description | Difficulty | Link | Source |",
        "|---:|---|---|---|---|---|",
    ]
    for row in items:
        lines.append(
            f'| {row["Question #"]} | {md_cell(row["Title"])} | '
            f'{md_cell(row["Description"])} | {md_cell(row.get("Difficulty", ""))} | '
            f'{md_cell(row["Question Link"])} | {md_cell(row.get("Source", ""))} |'
        )
    lines.append("")
    return "\n".join(lines)


def main():
    with (ROOT / "question_bank.csv").open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))

    sections = OrderedDict()
    for row in rows:
        sections.setdefault(row["Section"], []).append(row)

    created = 0
    for section, items in sections.items():
        section_dir = ROOT / section_folder(section)
        section_dir.mkdir(parents=True, exist_ok=True)

        questions_file = section_dir / "questions.md"
        if not questions_file.exists():
            questions_file.write_text(questions_markdown(section, items), encoding="utf-8")

        for index, row in enumerate(items, start=1):
            filename = f"{index:02d}_{slug(row['Title'])}.py"
            path = section_dir / filename
            if path.exists():
                continue
            path.write_text(starter_file(row), encoding="utf-8")
            created += 1

    print(f"Created {created} starter Python files. Existing files were not overwritten.")


if __name__ == "__main__":
    main()
