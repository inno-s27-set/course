"""Audit the procedure review and compare scheduled and hypothetical learning references."""
from collections import Counter
from contextlib import redirect_stdout
import json
import sys

from plans import CURRICULUM, HELPERS, exercise_part, load_plans, load_registry, scheduled, scheduled_checks
from render.render_competencies import load_competencies
from render.render_tools import coverage, inventory

REVIEW = CURRICULUM / "tool-procedures.md"
RELATIONS = ("requires", "introduces", "practises", "assesses")
ACTIVATE = "LVL@CMP:run-known-revision//activate-shell/basic"
MATCH = "LVL@CMP:trace-behavior//match-events/basic"
COMPARE = "LVL@CMP:inspect-stored-state//compare-rows/"
# Trial additions only. The plan loader never sees these proposed references.
ADDITIONS = {
    "L1/shell-versus-host": ("introduces", ACTIVATE),
    "1.1/recover": ("practises", ACTIVATE),
    "4.1/connect-and-compare-checkout": ("practises", "LVL@CMP:run-known-revision//connect-host/basic"),
    "7.2/capture-switch": ("requires", "LVL@CMP:trace-behavior//capture-request/basic"),
}
# Local examples keyed by exact performance. An empty tuple means supplied or previously saved evidence.
BINDINGS = {
    "4.2/match-control-event": {MATCH: ("openobserve",)},
    "7.2/adapt-lookup": {COMPARE + "intermediate": ("psql",)},
    "C7.2/compare-choices": {COMPARE + "basic": ()},
}
VARIANTS = {
    "4.2/match-control-event": {MATCH: ()},
    "7.2/adapt-lookup": {COMPARE + "intermediate": ("psql", "pgadmin")},
    "C7.2/compare-choices": {COMPARE + "basic": ("psql",)},
}
CASES = ADDITIONS.keys() | BINDINGS.keys() | {"7.2/save-choices", "7.2/locate-handler"}


def rows(document, header):
    """Read one simple Markdown table, ignoring column padding."""
    lines = iter(document.splitlines())
    for line in lines:
        if line.startswith("|") and line.split("|")[1].strip() == header:
            next(lines)
            break
    else:
        raise ValueError(f"Missing {header} table")
    for line in lines:
        if not line.startswith("|"):
            break
        yield [cell.strip() for cell in line.strip().strip("|").split("|")]


def read_review(registry):
    document = REVIEW.read_text()
    intrinsic = {}
    proposed = set()
    tools = {f"r.tools.{name}" for name in registry["tools"]}
    for parent, key, tool, basic, intermediate, advanced in rows(document, "Parent"):
        if tool not in tools or not all((basic, intermediate, advanced)):
            raise ValueError(f"Incomplete proposal {key}")
        cmp_id = registry["competencies"][parent]
        proposed.add("+" + key)
        for level in ("basic", "intermediate", "advanced"):
            ref = f"LVL@{cmp_id}//{key}/{level}"
            if ref in intrinsic or ref in registry["levels"]:
                raise ValueError(f"Duplicate proposal {ref}")
            intrinsic[ref] = (tool.removeprefix("r.tools."),)

    existing = {ref.split("//")[1].split("/")[0] for ref in registry["levels"]}
    pairs = Counter()
    for case, tool, fit, reason in rows(document, "Operation"):
        if not reason or set(fit.split(", ")) - existing - proposed - {"Gap", "Incidental"}:
            raise ValueError(f"Review {case} / {fit}")
        pairs[case, registry["tools"][tool]] += 1
    return pairs, intrinsic


def derive(operation, intrinsic, bindings):
    """Keep each relationship and level. Never consult role or inventory for proficiency."""
    result = []
    for relation in RELATIONS:
        for ref in operation.get(relation, []):
            if not ref.startswith("LVL@"):
                continue
            choices = bindings.get(ref, intrinsic.get(ref))
            if choices is None:
                continue
            row = {"relationship": relation, "level": ref}
            if not choices:
                row["evidence"] = "supplied_or_saved"
            elif len(choices) > 1:
                row["one_of"] = choices
            elif ref in bindings:
                row["example"] = choices[0]
            else:
                row["procedure_tool"] = choices[0]
            result.append(row)
    return result


def selection(operation, check):
    tools = operation.get("tools")
    if tools is None or (check and "targeted" not in tools):
        return "unknown"
    return "selected" if tools.get("targeted") or tools.get("supporting") else "empty"


def compare(case, op, intrinsic, registry):
    trial = dict(op)
    if case in ADDITIONS:
        relation, ref = ADDITIONS[case]
        if ref not in intrinsic or relation not in op:
            raise ValueError(f"Invalid trial for {case}")
        trial[relation] = [*op[relation], ref]
    result = {}
    for label, source, bindings in [
        ("scheduled", op, BINDINGS.get(case, {})),
        ("trial", trial, VARIANTS.get(case, BINDINGS.get(case, {}))),
    ]:
        refs = {ref for relation in RELATIONS for ref in source.get(relation, [])}
        if bindings.keys() - refs or any(key not in registry["tools"] for keys in bindings.values() for key in keys):
            raise ValueError(f"Stale binding for {case}")
        result[label] = derive(source, intrinsic, bindings)
    return result


def attach_report(plans, examples):
    """Compare with the renderer, including its check eligibility and sampling rules."""
    data = load_competencies()
    tools = inventory()
    by_id = {example["operation"]: example for example in examples.values()}
    weeks = {example["week"] for example in examples.values()}
    for plan in plans.values():
        if plan["week"] not in weeks:
            continue
        key = plan["key"]
        profiles = data["pilot"] if key == "count" else data.get("checks", {}).get(key, {})
        uses, _ = coverage(plan, profiles, tools)
        for use in uses:
            # Activities carry an action after the ID. Checks can group several IDs.
            for ref in use.operation.partition(" · ")[0].split(", "):
                if ref in by_id:
                    by_id[ref]["report"].append({"tool": use.tool, "category": use.category,
                                                 "detail": use.detail, "source": use.source})


def audit(plans, registry):
    reviewed, intrinsic = read_review(registry)
    actual = Counter()
    examples = {}
    owners = {}
    for plan in plans.values():
        for check, parents in [(False, scheduled(plan)), (True, scheduled_checks(plan))]:
            for index, parent in enumerate(parents, 1):
                for order, op in enumerate(parent.get("operations", []), 1):
                    targets = op.get("tools", {}).get("targeted", [])
                    if not targets:
                        continue
                    if parent in plan.get("quiz-questions", []):
                        raise ValueError("Private quiz targets require a private review")
                    exercise = exercise_part(op["id"])
                    scope = f"L{plan['week']}"
                    if exercise:
                        lab, ex = exercise.split("//")
                        scope = f"{'C' if check else ''}{int(lab[-2:])}.{int(ex[3:])}"
                    case = f"{scope}/{op['key']}"
                    if case in owners:
                        raise ValueError(f"Ambiguous review key {case}")
                    owners[case] = op["id"]
                    actual.update((case, tool) for tool in targets)
                    if case in CASES:
                        examples[case] = {
                            "week": plan["week"], "operation": op["id"], "report": [],
                            "parent_order": index, "operation_order": order,
                            "parent_minutes": parent.get("minutes"), "checkpoint": parent.get("checkpoint"),
                            "actor": "check" if check else parent.get("actor", "student"),
                            "guidance": parent.get("guidance") if check else op["role"],
                            "support": op.get("support", parent.get("support")),
                            "changed_case": op.get("changed-case"),
                            "references": {key: op[key] for key in RELATIONS if key in op},
                            "inventory": op.get("tools"), "selection": selection(op, check),
                            **compare(case, op, intrinsic, registry),
                        }
    if actual != reviewed or CASES != examples.keys():
        raise ValueError(f"Missing {actual - reviewed}, stale {reviewed - actual}, absent {CASES - examples.keys()}")
    attach_report(plans, examples)
    print(f"Verified {actual.total()} pairs across {len(owners)} operations.", file=sys.stderr)
    return examples


if __name__ == "__main__":
    with redirect_stdout(sys.stderr):
        examples = audit(load_plans(), load_registry(HELPERS.parent))
    for example in examples.values():
        print(json.dumps(example))
