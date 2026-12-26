"""Generate shared Nickel bindings from course catalogs and weekly outcomes."""
import argparse
import json
import os
from pathlib import Path
import re

from nickel import NickelException, run as nickel_run

from catalog_records import load_records
from plans import HELPERS, ITEM_FOLDERS, catalogue_title, nickel_error_text, outcome_ref
from wiki import build

FOLDERS = (ITEM_FOLDERS["CMP-"],)


def bindings(design, folder):
    namespace, directory = folder.split("/")
    catalog = design / namespace
    index = (catalog / "README.md").read_text()
    indexed = set(re.findall(rf"\({directory}/([^/)#]+)\.md(?:#[^)]*)?\)", index))
    records = {path.stem: path for path in (design / folder).glob("*.md")}
    if not records or indexed != records.keys():
        raise ValueError(f"{namespace}: missing records {sorted(indexed - records.keys())}, "
                         f"unindexed records {sorted(records.keys() - indexed)}")

    sources = load_records(design / folder, kind="competency", prefix="CMP")
    if sources.keys() != records.keys():
        raise ValueError(f"{namespace}: missing sources {sorted(records.keys() - sources.keys())}, "
                         f"missing pages {sorted(sources.keys() - records.keys())}")
    for ref in sources:
        catalogue_title(ref, folder, design)
    return {record["key"]: ref for ref, record in sources.items()}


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
            if not isinstance(key, str) or not re.fullmatch(r"[a-z][a-z0-9]*(?:_[a-z0-9]+)*", key):
                raise ValueError(f"{path}: expected a snake_case key")
            if not isinstance(ident, str) or not re.fullmatch(r"OUT-[0-9]{2}", ident):
                raise ValueError(f"{path}: invalid outcome ID {ident}")
            if key in entries or ident in entries.values():
                raise ValueError(f"{path}: duplicate outcome key or ID {key} / {ident}")
            entries[key] = ident
        yield plan, entries


def generate(design, check):
    notice = build.generated_notice("render_registry.py", "wiki/wiki.ncl",
                                    "design/competencies/cmp/CMP-*.ncl",
                                    "design/plans/plan/PLAN-*/outcomes.ncl", nickel=True)
    lines = [notice, 'let wiki = import "../wiki/registry.ncl" in', "{"]
    wiki = build.load(design.parent / "wiki")
    terms = wiki["course_terms"]
    paths = {}
    for entry in wiki["entries"]:
        group, topic, key = entry["path"]
        if "/" in topic:
            topic = json.dumps(topic)
        paths[entry["id"]] = f"{group}.{topic}.{key}"
    lines.append("  topics = wiki.topics,")
    for entry in wiki["examples"]:
        group, *fields = entry["path"]
        path = ".".join(json.dumps(field) for field in fields)
        lines.append(f'  {group}.{path} = "{entry["id"]}",')
    for kind in ("concept", "principle", "tool"):
        lines.append(f"  {kind}s = {{")
        for ref, term in sorted(terms.items()):
            if term["kind"] == kind:
                lines.append(f'    {term["key"]} = wiki.{paths[ref]},')
        lines.append("  },")
    for folder in FOLDERS:
        namespace = folder.split("/")[0]
        lines.append(f"  {namespace} = {{")
        for key, ref in bindings(design, folder).items():
            lines.append(f'    {key} = "{ref}",')
        lines.append("  },")
    lines.append("  outcomes = {")
    for plan, entries in outcome_bindings(design):
        lines.append(f"    plan_{plan[5:]} = {{")
        for key, ident in entries.items():
            lines.append(f'      {key} = "{outcome_ref(plan, ident)}",')
        lines.append("    },")
    result = "\n".join([*lines, "  },", "}", ""])
    output = design / "registry.ncl"
    if check:
        if not output.is_file() or output.read_text() != result:
            raise ValueError("Stale registry.ncl. Run uv run python design/helpers/render_registry.py")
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
