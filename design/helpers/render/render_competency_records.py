"""Generate the competency pages and index table from CMP sources."""
if not __package__:
    import _bootstrap

import argparse
from textwrap import indent

from catalog_records import generate_records, index_table
from plans import HELPERS, generated_notice


def render_indicator(indicator):
    lines = [f"### {indicator['action']} (`{indicator['key']}`)"]
    for name in ("basic", "intermediate", "advanced"):
        level = indicator["levels"][name]
        lines.append(f"- **{name.capitalize()}.**\n{indent(level['performance'], '  ')}")
        lines.append(f"  **Evidence.**\n{indent(level['evidence'], '  ')}")
    return lines[0] + "\n\n" + "\n".join(lines[1:])


def render_overview(record):
    if "indicators" in record:
        sections = ["## Description", record["description"], "## Proficiency by indicator",
                    "Judge each action separately and record any guidance supplied. "
                    "Leave unobserved actions unclassified. These levels do not set passing requirements."]
    else:
        sections = ["## Expected performance", record["expected_performance"], "## Observable evidence",
                    "\n".join("- " + item.replace("\n", "\n  ") for item in record["observable_evidence"])]
    if "evidence_notes" in record:
        sections.append(record["evidence_notes"])
    sections.extend(render_indicator(item) for item in record.get("indicators", []))
    return "\n\n".join(sections)


def render(ref, record):
    exam = record["exam"]
    required = exam["coverage"] == "Required"
    heading = "Evidence in the exam pilot" if required else "Practice and individual evidence"
    individual = "Individual submission" if required else "Possible individual demonstration"
    minimum = (f"[Proposed minimum](../../assessment/grading.md#proposed-minimums) · {exam['area']}"
               if required else "Passing minimum")
    notice = generated_notice("render_competency_records.py", f"design/competencies/cmp/{record['key']}.ncl")
    return f"""{notice}

# {ref} · {record['title']}

{render_overview(record)}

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
        rows.append((f"[{ref}](cmp/{record['key']}.md)", record["title"], record["status"],
                     f"{exam['coverage']} · {exam['summary']}"))
    notice = generated_notice("render_competency_records.py", "design/competencies/cmp/*.ncl",
                           subject="table")
    return index_table(notice, rows)


def generate(design=HELPERS.parent, check=False):
    return generate_records(design / "competencies/cmp", check, kind="competency",
                            prefix="CMP", render=render, index=table)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    try:
        generate(check=parser.parse_args().check)
    except ValueError as error:
        parser.error(str(error))
