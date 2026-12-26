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
    return generate_records(design / "competencies/cmp", check, kind="competency",
                            prefix="CMP", render=render, index=table)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    try:
        generate(check=parser.parse_args().check)
    except ValueError as error:
        parser.error(str(error))
