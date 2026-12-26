"""Generate shared Nickel bindings from course catalogs and weekly outcomes."""
if not __package__:
    import _bootstrap

import argparse
import json
import re

from render.render_competency_records import generate as competency_records
from plans import HELPERS
from wiki import build


def outcome_bindings(design):
    for path in sorted((design / "plans/plan").glob("PLAN-*/outcomes.ncl")):
        plan = path.parent.name
        if not re.fullmatch(r"PLAN-[0-9]{2}", plan):
            raise ValueError(f"Invalid plan ID {plan}")
        yield plan


def generate(design, check):
    notice = build.generated_notice("render_registry.py", "wiki/wiki.ncl",
                                    "design/competencies/cmp/*.ncl",
                                    "design/plans/plan/PLAN-*/outcomes.ncl", nickel=True)
    lines = [notice, 'let wiki = import "../wiki/registry.ncl" in',
             'let identities = fun plan => std.record.map (fun name _ => { id = "OUT@%{plan}//%{name}", key = name }) in',
             "{"]
    wiki = build.load(design.parent / "wiki")
    terms = wiki["course-terms"]
    paths = {}
    for entry in wiki["entries"]:
        group, topic, key = entry["path"]
        if "/" in topic:
            topic = json.dumps(topic)
        paths[entry["id"]] = f"{group}.{topic}.{key}"
    lines.append("  topics = wiki.topics,")
    lines.append('  examples = std.record.map (fun key example => example & { id = "EXAMPLE:%{key}" }) wiki.examples,')
    for kind in ("concept", "principle", "tool"):
        lines.append(f"  {kind}s = {{")
        for ref, term in sorted(terms.items()):
            if term["kind"] == kind:
                lines.append(f'    {term["key"]} = wiki.{paths[ref]},')
        lines.append("  },")
    lines.append("  competencies = {")
    for record in competency_records(design, check=True).values():
        key = record["key"]
        lines.append(f'    {key} = import "competencies/cmp/{key}.ncl",')
    lines.append("  },")
    lines.append("  outcomes = {")
    for plan in outcome_bindings(design):
        # Keep the import visible to NLS so field navigation reaches the authored record.
        lines.append(f'    {plan.lower()} = let definitions = import "plans/plan/{plan}/outcomes.ncl" in')
        lines.append(f'      definitions & identities "{plan}" definitions,')
    result = "\n".join([*lines, "  },", "}", ""])
    output = design / "registry.ncl"
    if check:
        if not output.is_file() or output.read_text() != result:
            raise ValueError("Stale registry.ncl. Run uv run python design/helpers/render/render_registry.py")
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
