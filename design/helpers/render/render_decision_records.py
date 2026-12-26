"""Generate course decision pages and the index table from CDR sources."""
if not __package__:
    import _bootstrap

import argparse

from catalog_records import generate_records, index_table
from plans import HELPERS, generated_notice


def render(ref, record):
    notice = generated_notice("render_decision_records.py", f"design/course-decisions/cdr/{record['key']}.ncl")
    parts = [notice, f"# {ref} · {record['title']}", record["introduction"]]
    for section in record["sections"]:
        parts.extend([f"## {section['heading']}", section["text"]])
    return "\n\n".join(parts) + "\n"


def table(records):
    rows = [("CDR", "Course decision", "Status")]
    for ref, record in records.items():
        rows.append((f"[{ref}](cdr/{record['key']}.md)", record["title"], record["status"]))
    notice = generated_notice("render_decision_records.py", "design/course-decisions/cdr/*.ncl",
                              subject="table")
    return index_table(notice, rows)


def generate(design=HELPERS.parent, check=False):
    return generate_records(design / "course-decisions/cdr", check, kind="decision",
                            prefix="CDR", render=render, index=table)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    try:
        generate(check=parser.parse_args().check)
    except ValueError as error:
        parser.error(str(error))
