"""Generate tool pages and the grouped inventory from TOOL sources."""
import argparse

from catalog_records import generate_records
from plans import HELPERS

GROUPS = {
    "lab": """### Lab work

Students use these interfaces to inspect evidence, change code or check a result.""",
    "environment": """### Environment setup

Set up direnv and its shell hook on the host. Verify the project environment in a fresh terminal before installing dependencies.""",
    "supplied": """### Supplied commands

Students follow the lab instructions and check the result. Staff maintain the tasks and scripts.""",
    "candidate": """### Candidates for particular exercises

Prefer Playwright for the browser exercise. Choose a type checker when preparing the Python checks. Keep the other options here until the exercises settle.""",
    "stack": "### Application stack",
}


def render(ref, record):
    if "description" in record:
        body = record["description"]
    else:
        body = f"## Lab setup\n\n{record['setup']}\n\n## Example\n\n{record['example']}"
    return f"""---
key: {record['key']}
kind: {record['kind']}
status: {record['status']}
---

# {ref} · {record['title']}

<!-- Generated from {ref}.ncl by render_tool_records.py -->

{body}
"""


def listing(records):
    sections = []
    for group, intro in GROUPS.items():
        entries = {}
        for ref, record in records.items():
            if record["group"] != group:
                continue
            order = record["order"]
            if order in entries:
                raise ValueError(f"{ref}: duplicate order {order} in {group}")
            note = f" {record['index_note']}" if "index_note" in record else ""
            entries[order] = f"- [{ref} · {record['title']}](tool/{ref}.md){note}"
        if entries:
            sections.append(intro + "\n\n" + "\n".join(entries[i] for i in sorted(entries)))
    return "\n\n".join(sections)


def generate(design=HELPERS.parent, check=False):
    generate_records(design / "tools/tool", check, kind="tool",
                     prefix="TOOL", render=render, index=listing)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    try:
        generate(check=parser.parse_args().check)
    except ValueError as error:
        parser.error(str(error))
