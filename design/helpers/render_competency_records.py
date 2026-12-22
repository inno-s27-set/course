"""Generate the competency pages and index table from CMP sources."""
import argparse
import re
from textwrap import indent

from plans import HELPERS, export_nickel


def render(ref, record):
    exam = record["exam"]
    required = exam["coverage"] == "Required"
    heading = "Evidence in the exam pilot" if required else "Practice and individual evidence"
    individual = "Individual submission" if required else "Possible individual demonstration"
    minimum = (f"[Proposed minimum](../../assessment/grading.md#proposed-minimums) · {exam['area']}"
               if required else "Passing minimum")
    evidence = "\n".join("- " + item.replace("\n", "\n  ") for item in record["observable_evidence"])
    if "evidence_notes" in record:
        evidence += "\n\n" + record["evidence_notes"]
    return f"""---
key: {record['key']}
status: {record['status']}
---

# {ref} · {record['title']}

<!-- Generated from {ref}.ncl by render_competency_records.py -->

## Expected performance

{record['expected_performance']}

## Observable evidence

{evidence}

## {heading}

- **Lab practice.**
{indent(record['lab_practice'], '  ')}
- **{individual}.**
{indent(exam['individual_evidence'], '  ')}
- **{minimum}.**
{indent(exam['minimum'], '  ')}

See the [shared limits on live assessment](../README.md#what-the-exam-can-establish).

## Dependencies

{record['dependencies']}

## Permitted support

{record['permitted_support']}

## Why it matters

{record['rationale']}
"""


def table(records):
    rows = [("CMP", "Title", "Status", "Exam pilot")]
    for ref, record in records.items():
        exam = record["exam"]
        rows.append((f"[{ref}](cmp/{ref}.md)", record["title"], record["status"],
                     f"{exam['coverage']} · {exam['summary']}"))
    widths = [max(map(len, column)) for column in zip(*rows)]
    rows.insert(1, ["-" * width for width in widths])
    return "\n".join("| " + " | ".join(cell.ljust(w) for cell, w in zip(row, widths)) + " |"
                     for row in rows)


def generate(design=HELPERS.parent, check=False):
    folder = design / "competencies/cmp"
    records = {}
    keys = set()
    for path in sorted(folder.glob("*.ncl")):
        if not re.fullmatch(r"CMP-[0-9]{3}", path.stem):
            raise ValueError(f"Invalid competency ID in {path}")
        record = export_nickel(path, folder.parent / "competency.ncl")
        if record["key"] in keys:
            raise ValueError(f"{path}: duplicate key {record['key']}")
        keys.add(record["key"])
        records[path.stem] = record
    if not records:
        raise ValueError(f"No competency sources in {folder}")
    pages = {folder / f"{ref}.md": render(ref, record) for ref, record in records.items()}
    if orphans := set(folder.glob("CMP-*.md")) - pages.keys():
        raise ValueError(f"Missing competency sources for {sorted(orphans)}")
    for path, content in pages.items():
        for ref in re.findall(r"\((CMP-[^/)#]+)\.md(?:#[^)]*)?\)", content):
            if ref not in records:
                raise ValueError(f"{path}: unknown competency {ref}")

    guide = folder.parent / "README.md"
    start, end = "<!-- Competencies -->", "<!-- End competencies -->"
    before, marker, rest = guide.read_text().partition(start)
    _, closing, after = rest.partition(end)
    if not marker or not closing:
        raise ValueError(f"Missing competency index markers in {guide}")
    pages[guide] = before + "\n\n".join([start, table(records), end]) + after
    for path, content in pages.items():
        if check:
            if not path.is_file() or path.read_text() != content:
                raise ValueError(f"Stale {path}. Regenerate with render_competency_records.py")
        else:
            path.write_text(content)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    try:
        generate(check=parser.parse_args().check)
    except ValueError as error:
        parser.error(str(error))
