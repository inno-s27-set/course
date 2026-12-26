"""Generate assumption pages and the index from Nickel sources."""
if not __package__:
    import _bootstrap

import argparse

from catalog_records import generate_records
from plans import HELPERS, generated_notice


def render(ref, record):
    notice = generated_notice("render_assumption_records.py", f"design/assumptions/asm/{record['key']}.ncl")
    return f"""---
status: {record['status']}
---

{notice}

# {ref} · {record['title']}

{record['claim']}

## Basis

{record['basis']}

## Check

{record['check']}

## Design implications

{record['design_implications']}

## Evidence

{record['evidence']}
"""


def index(records):
    notice = generated_notice("render_assumption_records.py", "design/assumptions/asm/*.ncl", subject="index")
    entries = [f"- [{ref}](asm/{record['key']}.md) — {record['title']} ({record['status']})"
               for ref, record in records.items()]
    return notice + "\n\n" + "\n".join(entries)


def generate(design=HELPERS.parent, check=False):
    return generate_records(design / "assumptions/asm", check, kind="assumption",
                            prefix="ASM", render=render, index=index)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    try:
        generate(check=parser.parse_args().check)
    except ValueError as error:
        parser.error(str(error))
