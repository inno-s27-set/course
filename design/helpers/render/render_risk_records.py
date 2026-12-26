"""Generate risk pages and the ranked risk index from Nickel sources."""
if not __package__:
    import _bootstrap

import argparse
import json

from catalog_records import generate_records, index_table
from plans import HELPERS, generated_notice


RATINGS = {"low": 1, "medium": 2, "high": 3}
STATUSES = ("open", "monitoring", "closed")


def render(ref, record):
    notice = generated_notice("render_risk_records.py", f"design/risks/risk/{record['key']}.ncl")
    return f"""---
status: {record['status']}
iteration: {json.dumps(record['iteration'], ensure_ascii=False)}
owner: {json.dumps(record['owner'], ensure_ascii=False)}
likelihood: {record['likelihood']}
impact: {record['impact']}
---

{notice}

# {ref} · {record['title']}

{record['event']}

## Likelihood

{record['likelihood_reason']}

## Impact

{record['impact_reason']}

## Response to test

### Review trigger

{record['review_trigger']}

### Prevention

{record['prevention']}

### If triggered

{record['contingency']}

### Verification

{record['verification']}

### Remaining exposure

{record['remaining_exposure']}

## Next review

{record['next_review']}
"""


def exposure(record):
    return RATINGS[record["impact"]] * RATINGS[record["likelihood"]]


def priority(record):
    return (STATUSES.index(record["status"]), -exposure(record),
            -RATINGS[record["impact"]], record["key"])


def table(records):
    rows = [("ID", "Risk", "Status", "Impact", "Likelihood", "Exposure", "Owner")]
    for record in sorted(records.values(), key=priority):
        rows.append((f"[{record['id']}](risk/{record['key']}.md)", record["title"],
                     record["status"], record["impact"].title(), record["likelihood"].title(),
                     str(exposure(record)), record["owner"]))
    notice = generated_notice("render_risk_records.py", "design/risks/risk/*.ncl", subject="table")
    return index_table(notice, rows)


def generate(design=HELPERS.parent, check=False):
    return generate_records(design / "risks/risk", check, kind="risk",
                            prefix="RISK", render=render, index=table)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    try:
        generate(check=parser.parse_args().check)
    except ValueError as error:
        parser.error(str(error))
