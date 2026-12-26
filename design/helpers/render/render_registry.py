"""Generate shared Nickel bindings from course catalogs and weekly outcomes."""
if not __package__:
    import _bootstrap

import argparse
import json
import os
from pathlib import Path
import re

from nickel import NickelException, run as nickel_run

from render.render_competency_records import generate as competency_records
from plans import HELPERS, nickel_error_text
from wiki import build


def outcome_bindings(design):
    for path in sorted((design / "plans/plan").glob("PLAN-*/outcomes.ncl")):
        plan = path.parent.name
        if not re.fullmatch(r"PLAN-[0-9]{2}", plan):
            raise ValueError(f"Invalid plan ID {plan}")
        # Project only the keys and IDs so generation needs no existing registry.
        source = ('std.array.map (fun o => { key = o.key, id = o.id }) '
                  '((import "outcomes.ncl") {})')
        # py-nickel searches the process cwd before import_paths; run from
        # the plan directory so "outcomes.ncl" resolves beside the plan.
        cwd = Path.cwd()
        try:
            os.chdir(path.parent)
            outcomes = json.loads(nickel_run(source, import_paths=[str(path.parent)]))
        except NickelException as error:
            raise ValueError(f"{path}: {nickel_error_text(error)}") from error
        finally:
            os.chdir(cwd)
        entries = {}
        for outcome in outcomes:
            key, ident = outcome["key"], outcome["id"]
            if not isinstance(key, str) or not re.fullmatch(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*", key):
                raise ValueError(f"{path}: expected a kebab-case key")
            if not isinstance(ident, str) or not re.fullmatch(r"OUT-[0-9]{2}", ident):
                raise ValueError(f"{path}: invalid outcome ID {ident}")
            if key in entries or ident in entries.values():
                raise ValueError(f"{path}: duplicate outcome key or ID {key} / {ident}")
            entries[key] = ident
        yield plan


def generate(design, check):
    notice = build.generated_notice("render_registry.py", "wiki/wiki.ncl",
                                    "design/competencies/cmp/*.ncl",
                                    "design/plans/plan/PLAN-*/outcomes.ncl", nickel=True)
    lines = [notice, 'let wiki = import "../wiki/registry.ncl" in',
             'let by-key = fun plan =>',
             '  std.array.fold_left (fun acc o =>',
             '    acc & { "%{o.key}" = o & { id | force = "OUT@%{plan}//%{o.id}" } }',
             '  ) {}',
             'in',
             'let rec registry =', "{"]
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
        lines.append(f'    {plan.lower()} = by-key "{plan}" ((import "plans/plan/{plan}/outcomes.ncl") registry),')
    result = "\n".join([*lines, "  },", "}", "in registry", ""])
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
