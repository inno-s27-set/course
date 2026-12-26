"""Generate pain point pages and the index from Nickel sources."""
import argparse

from catalog_records import generate_records, index_table
from plans import HELPERS, generated_notice


def render(ref, record):
    notice = generated_notice("render_pain_point_records.py", f"design/pain-points/pp/{record['key']}.ncl")
    return f"""---
status: {record['status']}
---

{notice}

# {ref} · {record['title']}

## Context and observation

{record['observation']}

## Impact

{record['impact']}

## Proposed solutions

{record['proposed_solutions']}

## Source and limitations

{record['source']}
"""


def table(records):
    rows = [("ID", "Difficulty", "Iteration or context", "Status")]
    for ref, record in records.items():
        rows.append((f"[{ref}](pp/{record['key']}.md)", record["title"],
                     record["context"], record["status"]))
    notice = generated_notice("render_pain_point_records.py", "design/pain-points/pp/*.ncl", subject="table")
    return index_table(notice, rows)


def generate(design=HELPERS.parent, check=False):
    return generate_records(design / "pain-points/pp", check, kind="pain_point",
                            prefix="PP", render=render, index=table)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    try:
        generate(check=parser.parse_args().check)
    except ValueError as error:
        parser.error(str(error))
