"""Generate threshold of success pages and the index from Nickel sources."""
if not __package__:
    import _bootstrap

import argparse

from catalog_records import generate_records, index_table
from plans import HELPERS, generated_notice


def render(ref, record):
    notice = generated_notice("render_tos_records.py", f"design/threshold-of-success/tos/{record['key']}.ncl")
    heading = "Proposed goal" if record["status"] == "proposed" else "Goal"
    return f"""---
status: {record['status']}
iteration: {record['iteration']}
reviewer: {record['reviewer']}
---

{notice}

# {ref} · {record['title']}

## Failure

{record['failure']}

## Success

{record['success']}

## {heading}

{record['goal']}

## Rationale

{record['rationale']}

## Evidence collection

{record['evidence_collection']}

## Evaluation

{record['evaluation']}
"""


def table(records):
    rows = [("ID", "Goal", "Iteration", "Status")]
    for ref, record in records.items():
        rows.append((f"[{ref}](tos/{record['key']}.md)", record["title"],
                     record["iteration"], record["status"]))
    notice = generated_notice("render_tos_records.py", "design/threshold-of-success/tos/*.ncl", subject="table")
    return index_table(notice, rows)


def generate(design=HELPERS.parent, check=False):
    return generate_records(design / "threshold-of-success/tos", check, kind="tos",
                            prefix="TOS", render=render, index=table)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    try:
        generate(check=parser.parse_args().check)
    except ValueError as error:
        parser.error(str(error))
