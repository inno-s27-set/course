"""Generate the competency pages, index table and SET expectations from CMP sources."""
if not __package__:
    import _bootstrap

import argparse
from textwrap import indent

from catalog_records import generate_records, index_table
from plans import HELPERS, generated_notice


def expectations(indicator):
    labels = {"none_required": "None required", "no_minimum": "No passing minimum"}
    values = indicator["expectations"]
    return tuple(labels.get(values[field], values[field].capitalize())
                 for field in ("entry", "minimum", "target"))


def overview(records):
    rows = [("Competency", "Indicator", "Entry", "Minimum", "Target")]
    unmigrated = []
    for record in records.values():
        link = f"[{record['title']}](../competencies/cmp/{record['key']}.md)"
        if "indicators" not in record:
            unmigrated.append(f"- {link}")
            continue
        for item in record["indicators"]:
            rows.append((link, item["action"].replace("|", r"\|"), *expectations(item)))
    notice = generated_notice("render_competency_records.py", "design/competencies/cmp/*.ncl")
    intro = """# Proposed SET proficiency expectations

Open a competency to see the performance and evidence for each level.
These proposals do not change the [exam grading rules](../assessment/grading.md).

- **Entry** describes what instructors can assume at course start. None required means teaching can start without prior proficiency.
- **Minimum** describes what a student would need to demonstrate to pass. No passing minimum means students practise the action without a separate pass requirement.
- **Target** describes what regular teaching and practice aim to develop. It can equal or exceed the minimum.

Pending means instructors have yet to decide. Each judgment applies to one action."""
    text = index_table(notice + "\n\n" + intro, rows)
    if unmigrated:
        text += "\n\n## Competencies awaiting indicators\n\nThese competencies have no defined indicator expectations yet.\n\n"
        text += "\n".join(unmigrated)
    return text + "\n"


def render_indicator(indicator):
    lines = [f"### {indicator['action']} (`{indicator['key']}`)"]
    entry, minimum, target = expectations(indicator)
    lines.append(f"**Entry** {entry} · **Minimum** {minimum} · **Target** {target}\n")
    for name in ("basic", "intermediate", "advanced"):
        level = indicator["levels"][name]
        lines.append(f"- **{name.capitalize()}.**\n{indent(level['performance'], '  ')}")
        lines.append(f"  **Evidence.**\n{indent(level['evidence'], '  ')}")
    return lines[0] + "\n\n" + "\n".join(lines[1:])


def render(ref, record):
    notice = generated_notice("render_competency_records.py", f"design/competencies/cmp/{record['key']}.ncl")
    sections = [notice, f"# {ref} · {record['title']}"]
    if "indicators" in record:
        sections.extend(["## Description", record["description"]])
    else:
        sections.extend(["## Expected performance", record["expected_performance"]])
    sections.extend(["## Why it matters", record["rationale"]])
    if "indicators" in record:
        sections.append("## Proficiency by indicator")
        sections.append("See [proposed SET expectations](../../curriculum/expectations.md) for the meaning "
                        "of entry, minimum and target. These proposals do not change grading rules.")
        sections.extend(render_indicator(item) for item in record["indicators"])
    else:
        sections.append("## Observable evidence")
        sections.append("\n".join("- " + indent(item, "  ").lstrip() for item in record["observable_evidence"]))
    return "\n\n".join(sections) + "\n"


def table(records):
    rows = [("CMP", "Title", "Status")]
    for ref, record in records.items():
        rows.append((f"[{ref}](cmp/{record['key']}.md)", record["title"], record["status"]))
    notice = generated_notice("render_competency_records.py", "design/competencies/cmp/*.ncl",
                           subject="table")
    return index_table(notice, rows)


def generate(design=HELPERS.parent, check=False):
    records = generate_records(design / "competencies/cmp", check, kind="competency",
                               prefix="CMP", render=render, index=table)
    path = design / "curriculum/expectations.md"
    content = overview(records)
    if check:
        if not path.is_file() or path.read_text() != content:
            raise ValueError(f"Stale {path}. Regenerate with render_competency_records.py")
    else:
        path.write_text(content)
    return records


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    try:
        generate(check=parser.parse_args().check)
    except ValueError as error:
        parser.error(str(error))
