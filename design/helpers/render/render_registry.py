"""Generate shared Nickel bindings from course catalogs."""
if not __package__:
    import _bootstrap

import argparse
import json

from render.render_competency_records import generate as competency_records
from plans import HELPERS
from wiki import build


def generate(design, check):
    notice = build.generated_notice("render_registry.py", "wiki/wiki.ncl",
                                    "design/competencies/cmp/*.ncl", nickel=True)
    lines = [notice, 'let wiki = import "../wiki/registry.ncl" in',
             "{"]
    wiki = build.load(design.parent / "wiki")
    terms = wiki["course-terms"]
    lines.append("  topics = wiki.topics,")
    lines.append('  examples = std.record.map (fun key example => example & { id = "EXAMPLE:%{key}" }) wiki.examples,')
    for group in ("concepts", "principles", "tools"):
        # Merging whole records lets nls follow fields to their wiki definitions.
        # Mixed topics still need explicit aliases to exclude non-course terms.
        sources = []
        aliases = []
        for topic, entries in sorted(wiki["registry"][group].items()):
            name = json.dumps(topic) if "/" in topic else topic
            source = f"wiki.{group}.{name}"
            keys = sorted(key for key, entry in entries.items() if entry["id"] in terms)
            if keys and len(keys) == len(entries):
                sources.append(source)
            else:
                aliases.extend(f"    {key} = {source}.{key}," for key in keys)
        if aliases or not sources:
            sources.insert(0, "\n".join(["{", *aliases, "  }"]))
        lines.append(f"  {group} = " + "\n    & ".join(sources) + ",")
    lines.append("  competencies = {")
    # Keep the ID index independent of the competency imports. Those records
    # use contracts.ncl, which needs to validate operation references.
    ids = set(terms)
    for record in competency_records(design, check=True).values():
        ids.add(record["id"])
        for indicator in record["indicators"].values():
            ids.update(level["id"] for level in indicator["levels"].values())
        key = record["key"]
        lines.append(f'    {key} = import "competencies/cmp/{key}.ncl",')
    lines.append("  },")
    result = "\n".join([*lines, "}", ""])
    write_registry(design / "registry.ncl", result, check)
    index = [notice, "[", *(f'  "{ref}",' for ref in sorted(ids)), "]", ""]
    write_registry(design / "registry-ids.ncl", "\n".join(index), check)


def write_registry(output, result, check):
    if check:
        if not output.is_file() or output.read_text() != result:
            raise ValueError(f"Stale {output.name}. Run uv run python design/helpers/render/render_registry.py")
    else:
        output.write_text(result)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if the registry is stale")
    args = parser.parse_args()
    try:
        generate(HELPERS.parent, args.check)
    except ValueError as error:
        parser.error(str(error))
