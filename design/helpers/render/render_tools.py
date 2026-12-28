"""Generate the weekly tool exposure review with Python 3.11+."""
if not __package__:
    import _bootstrap

import argparse
from collections import defaultdict
from dataclasses import dataclass
import re

from format_views import format_page
from plans import (staff_supply, CURRICULUM, HELPERS, PLANS, activity_operations, course_terms, exercise_ends, exercise_part, generated_notice, load_plans,
                   assessed_tool_operations, check_tools, load_registry, operation_tools, operation_ref_for_step, scheduled, validate_operation, wiki_path)
from render.render_competencies import load_competencies

OUTPUT = CURRICULUM / "tools.md"
CATEGORIES = ("Staff supply", "Mentioned", "Demonstrated", "Practised", "Assumed",
              "Quiz", "Individual practical")
ASSESSMENT = {"Quiz": "Quiz", "Sample": "Individual practical"}


@dataclass(frozen=True)
class Use:
    category: str
    tool: str | None
    source: str
    detail: str = ""
    operation: str = ""


def inventory():
    return {ref: term["title"] for ref, term in sorted(course_terms().items())
            if term["kind"] == "tool"}


def coverage(plan, profiles, tools):
    """Emit checks after their checkpoint and keep missing evidence in sequence."""
    uses = []
    unknown = set()

    def record(category, refs, source, detail="", evidence=None):
        if refs is None:
            unknown.add(category)
            return
        if not isinstance(refs, list) or any(not isinstance(r, str) or r not in tools for r in refs):
            raise ValueError(f"Invalid tool references for {source}: {refs}")
        for ref in refs:
            operations = ", ".join(op["id"] for op in evidence[ref]) if evidence else ""
            uses.append(Use(category, ref, source, detail, operations))

    for activity, refs in staff_supply(plan):
        record("Staff supply", refs, activity)
    lecture = plan.get("lecture", {})
    for category in ("Mentioned", "Demonstrated"):
        record(category, lecture.get(category.lower() + "-tools"), "lecture")

    checks = defaultdict(list)
    if "checks" not in plan:
        unknown.add("Individual practical")
        if "quiz-questions" not in plan:
            unknown.add("Quiz")
    if profiles.keys() != {c["id"] for c in plan.get("checks", [])}:
        raise ValueError(f"Check IDs disagree with competency profiles in {plan['key']}")
    for check in plan.get("checks", []):
        checks[check["checkpoint"]].append(check)

    def record_assessment(check, category, detail):
        evidence, complete = assessed_tool_operations(check)
        if not complete:
            uses.append(Use(category, None, check["id"]))
            unknown.add(category)
        # Keep private solution operations out of the public tool report.
        record(category, list(evidence), check["id"], detail, evidence if category == "Individual practical" else None)

    for question in plan.get("quiz-questions", []):
        record_assessment(question, "Quiz", f"Proposed, {question['guidance']}")

    def assess(checkpoint):
        for check in checks.pop(checkpoint, []):
            key = check["id"]
            status, kind = profiles[key]
            if kind in ASSESSMENT:
                guidance = check.get("guidance", "guidance unknown")
                record_assessment(check, ASSESSMENT[kind], f"{status}, {guidance}")
            elif check_tools(check)[0]:
                raise ValueError(f"Unexpected assessed tools for {key}")

    if "activities" not in plan:
        unknown.update(("Practised", "Assumed"))
    steps = scheduled(plan)
    registry = load_registry(HELPERS.parent) if steps else None
    ends = exercise_ends(steps)
    for i, activity in enumerate(steps):
        operations = activity_operations(activity)
        for op in operations:
            validate_operation(op, activity.get("actor", "student"), activity["id"], registry)
            role = op["role"]
            if role == "assume":
                category = "Assumed"
            elif activity.get("actor") == "staff":
                category = "Demonstrated"
            else:
                category = "Practised"
            detail = {"practise": "guidance unknown", "assume": "", "introduce": ""}.get(role, role)
            if "tools" not in op:
                unknown.add(category)
            selection = op.get("tools")
            for tool in operation_tools(op) if selection is not None else [None]:
                supporting = isinstance(selection, dict) and tool in selection.get("supporting", [])
                uses.append(Use("Mentioned" if supporting else category, tool, activity["id"], detail,
                                f"{operation_ref_for_step(plan, activity, op)} · {op['action']}"))
        owner = activity.get("exercise")
        if ends.get(owner) == i:
            assess(owner)
    if checks:
        raise ValueError(f"Unknown checkpoints in {plan['key']}")
    return uses, unknown


def source_lines(path, activities=()):
    """Locate the authored plan fields for GitHub line links."""
    lines = {}
    activity_indent = None
    for number, line in enumerate(path.read_text().splitlines(), 1):
        if re.match(r"^\s*lecture\s*=", line):
            lines["lecture"] = number
        elif match := re.match(r"""^\s*id\s*=\s*["']([^"']+)["']""", line):
            lines[match[1]] = number
        elif match := re.match(r"^(\s*)activities(?:\s*\|[^=]+)?\s*=\s*\{", line):
            # Only direct children are activities. Nested operations may reuse their keys.
            activity_indent = len(match[1]) + 2
        elif match := re.match(r"^(\s*)([a-z][a-z0-9-]*)\s*=\s*\{", line):
            if len(match[1]) == activity_indent and match[2] in activities:
                lines[match[2]] = number
    return lines


def render(plans, data, root=None):
    tools = inventory()
    weekly, warnings = [], []
    evidence = defaultdict(list)
    appearances = defaultdict(list)
    practised = set()
    incomplete = set()
    seen = set()

    def names(refs, partial=False):
        items = sorted(tools[r] for r in refs)
        if partial:
            items.append("?")
        return ", ".join(items) or "—"

    for plan in sorted(plans.values(), key=lambda p: p["week"]):
        key, number = plan["key"], plan["week"]
        profiles = data["pilot"] if key == "count" else data.get("checks", {}).get(key, {})
        uses, unknown = coverage(plan, profiles, tools)
        path = f"plan/{plan['id']}/plan.ncl"
        anchors = source_lines(root / path) if root else {}
        session = f"lectures/lecture-{number:02}/session.ncl"
        source = root.parents[1] / session if root else None
        steps = {step["id"] for step in plan.get("lecture", {}).get("activities", [])}
        lecture_lines = source_lines(source, steps) if source and source.is_file() else {}
        by_category = defaultdict(set)
        prior_gap = incomplete - {"Staff supply"}
        for use in uses:
            anchor = f"#L{anchors[use.source]}" if use.source in anchors else ""
            link = f"[W{number} · {use.source}](../plans/{path}{anchor})"
            if use.category == "Staff supply":
                link = f"[W{number} · {use.source}](../../labs/lab-{number:02}/lab/lab.ncl)"
            elif use.source.startswith("ACT@") and exercise_part(use.source) in plan.get("exercises", {}):
                link = f"[W{number} · {use.source}](../plans/plan/{plan['id']}/README.md#operations-and-tools)"
            elif root and not anchor and any(c["id"] == use.source for c in plan.get("checks", [])):
                link = f"[W{number} · {use.source}](../plans/plan/{plan['id']}/README.md#assessment-coverage)"
            elif use.source in lecture_lines and not anchor:
                link = f"[W{number} · {use.source}](../../{session}#L{lecture_lines[use.source]})"
            elif root and not anchor and any(a["id"] == use.source for a in plan.get("activities", [])):
                link = f"[W{number} · {use.source}](../plans/plan/{plan['id']}/README.md#activity-schedule)"
            ref = use.tool
            if ref is None:
                issue = (f"Missing tool selection for {use.operation}" if use.operation
                         else "Tested tools unknown")
                warnings.append(f"- {link} — {issue} ({use.category}).")
                if use.category == "Practised":
                    incomplete.add("Practised")
                continue
            if use.category in ("Assumed", *ASSESSMENT.values()) and ref not in practised:
                reason = ("Prior practice unknown" if "Practised" in incomplete
                          else "No prior practice")
                warnings.append(f"- {link} — {tools[ref]} ({use.category}). {reason}.")
            if use.category == "Practised":
                practised.add(ref)
            by_category[use.category].add(ref)
            detail = " · ".join(filter(None, (use.category, use.operation, use.detail)))
            evidence[ref].append(f"- {link} — {detail}")

        current = {u.tool for u in uses if u.tool and u.category != "Staff supply"}
        for ref in current:
            appearances[ref].append(number)
        partial = unknown - {"Staff supply"}
        new = current - seen
        count = "?"
        if not prior_gap and (new or not partial):
            count = str(len(new)) + (" + ?" if partial else "")
        cells = [f"[{number}](../plans/{path})", count, names(new, bool(partial)),
                 names(current & seen, bool(partial or (prior_gap and new)))]
        cells.extend(names(by_category[c], c in unknown) for c in CATEGORIES)
        weekly.append("| " + " | ".join(cells) + " |")
        seen.update(current)
        incomplete.update(unknown)

    columns = ("Week", "New interfaces", "First recorded", "Reused", *CATEGORIES)
    notice = generated_notice("render_tools.py",
                              "design/plans/plan/PLAN-*/plan.ncl",
                              "design/curriculum/competencies.ncl",
                              "wiki/wiki.ncl")
    lines = [
        notice, "", "# Planned tool exposure", "",
        "A dash means reviewed and empty. A question mark marks incomplete records.",
        "First recorded lists the earliest evidence available, even when earlier weeks are unknown.",
        "New interfaces counts distinct first exposures only when earlier coverage is complete.",
        "Reuse requires a positive record in an earlier week. Staff supply counts toward neither.",
        "Individual practical checks sample students. They do not establish use by everyone.", "",
        "## Weekly summary", "",
        "| " + " | ".join(columns) + " |", "|" + " --- |" * len(columns), *weekly, "",
        "## Selections and prerequisites", "",
        "Only earlier student practice supports an assumption or check.",
        "Exercise questions follow the final operation in their exercise. Quizzes take place before the week’s activities.", "",
        *(warnings or ["No warnings."]), "",
        "## Tool matrix", "",
        "One recorded week means a single known appearance. Further uses may be missing.", "",
        "| Tool | First recorded | Later weeks | Recorded weeks |",
        "| --- | --- | --- | --- |",
    ]
    anchors = {ref: "tool-" + ref.rsplit("//", 1)[-1] for ref in tools}
    for ref, name in tools.items():
        weeks = appearances[ref]
        links = [f"[W{n}](#{anchors[ref]})" for n in weeks]
        missing = "?" if incomplete - {"Staff supply"} else "—"
        first = links[0] if links else missing
        later = ", ".join(links[1:]) or missing
        lines.append(f"| [{name}](../{wiki_path(ref)}) | {first} | {later} | {len(weeks)} |")
    lines += ["", "## Evidence"]
    for ref in sorted(evidence):
        lines += ["", f'<a id="{anchors[ref]}"></a>', "", f"### {tools[ref]}", "", *evidence[ref]]
    return "\n".join(lines) + "\n"


def generate(output, check):
    plans = load_plans()
    result = format_page(output, render(plans, load_competencies(), PLANS))
    if check:
        if not output.exists() or output.read_text() != result:
            raise ValueError("Stale tools.md. Regenerate with uv run python design/helpers/render/render_tools.py")
    else:
        output.write_text(result)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if the view is stale")
    args = parser.parse_args()
    try:
        generate(OUTPUT, args.check)
    except ValueError as error:
        parser.error(str(error))
