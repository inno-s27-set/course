"""Generate constraint pages and the topic index from CON sources."""
if not __package__:
    import _bootstrap

import argparse

from catalog_records import generate_records
from plans import HELPERS, generated_notice


def render(ref, record):
    notice = generated_notice("render_constraint_records.py", f"design/constraints/con/{record['key']}.ncl")
    return f"""{notice}

# {ref} · {record['title']}

{record['body']}
"""


def index(records):
    sections = [generated_notice("render_constraint_records.py", "design/constraints/con/*.ncl",
                                 subject="index")]
    for topic in ("Students and outcomes", "Time and staffing", "Environment and assessment"):
        entries = []
        for record in sorted(records.values(), key=lambda r: r["title"]):
            if record["topic"] == topic:
                retired = " (retired)" if record["status"] == "retired" else ""
                entries.append(f"- [{record['id']}](con/{record['key']}.md) — {record['title']}{retired}")
        if entries:
            sections.extend([f"### {topic}", "\n".join(entries)])
    return "\n\n".join(sections)


def generate(design=HELPERS.parent, check=False):
    return generate_records(design / "constraints/con", check, kind="constraint",
                            prefix="CON", render=render, index=index)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    try:
        generate(check=parser.parse_args().check)
    except ValueError as error:
        parser.error(str(error))
