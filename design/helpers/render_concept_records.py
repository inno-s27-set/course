"""Generate concept pages and the catalog list from CONCEPT sources."""
import argparse
import sys

from catalog_records import generate_records
from plans import HELPERS

sys.path.insert(0, str(HELPERS.parents[1]))
from wiki import build


def render(ref, record):
    context = f" — {record['context']}" if "context" in record else ""
    example = "\n".join(f"> {line}" if line else ">" for line in record["example"].splitlines())
    return f"""---
key: {record['key']}
status: {record['status']}
---

# {ref} · {record['title']}

<!-- Generated from {ref}.ncl by render_concept_records.py -->

{record['definition']}

[Student reference]({record['url']})

> **Example{context}.**
{example}
"""


def listing(records):
    return "\n".join(f"- [{ref} · {record['title']}](concept/{ref}.md)"
                     for ref, record in records.items())


def generate(design=HELPERS.parent, check=False):
    entries = build.load(design.parent / "wiki")["entries"]
    concepts = {entry["id"]: entry for entry in entries if entry["section"]["kind"] == "concept"}

    def resolve(path, record):
        entry = concepts.get(record["term"])
        if entry is None:
            raise ValueError(f"{path}: unknown wiki concept {record['term']}")
        term = entry["section"]
        anchor = term.get("target", term["key"])
        return {**record, "key": term["key"], "title": term["title"],
                "definition": term["definition"], "url": f"../../../wiki/{entry['page']}#{anchor}"}

    generate_records(design / "concepts/concept", check, kind="concept",
                     prefix="CONCEPT", render=render, index=listing, resolve=resolve)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    try:
        generate(check=parser.parse_args().check)
    except ValueError as error:
        parser.error(str(error))
