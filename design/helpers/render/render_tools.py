"""Generate the weekly tool exposure review with Python 3.11+."""
if not __package__:
    import _bootstrap

import argparse
from collections import defaultdict
from dataclasses import dataclass
import re

from format_views import format_page
from plans import (CURRICULUM, HELPERS, PLANS, activity_operations, course_terms, exercise_ends, exercise_part, generated_notice, load_plans,
                   tool_claims, unresolved_tools, validate_operation_tools, load_registry, operation_tools, operation_ref_for_step, scheduled, validate_operation, wiki_path)
from render.render_competencies import load_competencies

OUTPUT = CURRICULUM / "tools.md"
CATEGORIES = ("Mentioned", "Demonstrated", "Practised", "Assumed",
              "Quiz", "Individual practical")
ASSESSMENT = {"Quiz": "Quiz", "Sample": "Individual practical"}


@dataclass(frozen=True)
class Use:
    category: str
    tool: str | None
    source: str
    detail: str = ""
    operation: str = ""
    level: str = ""


def inventory():
    return {ref: term["title"] for ref, term in sorted(course_terms().items())
            if term["kind"] == "tool"}


def coverage(plan, profiles, tools):
    """Emit checks after their checkpoint and keep missing evidence in sequence."""
    uses = []
    unknown = set()

    def record(category, refs, source):
        if refs is None:
            unknown.add(category)
            return
        if not isinstance(refs, list) or any(not isinstance(r, str) or r not in tools for r in refs):
            raise ValueError(f"Invalid tool references for {source}: {refs}")
        for ref in refs:
            uses.append(Use(category, ref, source))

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

    registry = load_registry(HELPERS.parent)

    def record_operation(op, source, operation, guidance, category):
        if unresolved_tools(op):
            unknown.add(category)
            uses.append(Use(category, None, source, guidance, operation))
        claims = list(tool_claims(op, registry))
        selected = {c.choices[0] for c in claims if len(c.choices) == 1}
        for ref in operation_tools(op) + op.get("tools", {}).get("optional", []):
            if ref not in selected:
                uses.append(Use("Mentioned", ref, source, guidance, operation))
        for claim in claims:
            role = {"requires": "Assumed", "introduces": "Demonstrated",
                    "practises": "Practised", "assesses": category}[claim.relationship]
            context = f"{claim.relationship} {claim.level} · {claim.kind}"
            if len(claim.choices) != 1 or category == "Practice check":
                names = ", ".join(tools[t] for t in claim.choices)
                uses.append(Use("Evidence", None, source, " · ".join(filter(None, (
                    role, guidance, context, names))), operation, claim.level))
            else:
                uses.append(Use(role, claim.choices[0], source, f"{guidance} · {context}",
                                operation, claim.level))

    def record_assessment(check, category, detail):
        operations = check.get("operations", [])
        for op in operations:
            validate_operation_tools(op, registry)
        if not operations or category == "Quiz" and any("tools" not in op for op in operations):
            uses.append(Use(category, None, check["id"]))
            unknown.add(category)
        # Private solutions expose completeness only, even with a positive selection.
        if category != "Quiz":
            for op in operations:
                record_operation(op, check["id"], op["id"], detail, category)

    for question in plan.get("quiz-questions", []):
        record_assessment(question, "Quiz", f"Proposed, {question['guidance']}")

    def assess(checkpoint):
        for check in checks.pop(checkpoint, []):
            key = check["id"]
            status, kind = profiles[key]
            if kind in ASSESSMENT:
                guidance = check.get("guidance", "guidance unknown")
                record_assessment(check, ASSESSMENT[kind], f"{status}, {guidance}")
            elif kind == "Practice" and all("tools" not in op for op in check["operations"]):
                record_assessment(check, "Practice check", f"{status}, {check.get('guidance', 'guidance unknown')}")
            elif any(c.relationship == "assesses" and c.choices
                     for op in check["operations"] for c in tool_claims(op, registry)):
                raise ValueError(f"Unexpected assessed tools for {key}")

    if "activities" not in plan or any(not ex.get("activities") for ex in plan.get("exercises", {}).values()):
        unknown.update(("Practised", "Assumed"))
    steps = scheduled(plan)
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
            operation = f"{operation_ref_for_step(plan, activity, op)} · {' '.join(op['action'].splitlines())}"
            record_operation(op, activity["id"], operation, detail, category)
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
    weekly, warnings, environments, other = [], [], [], []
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
        groups = defaultdict(set)

        def collect_environment(actor, operations):
            for op in operations:
                groups[actor].update(operation_tools(op))
                groups["optional"].update(op.get("tools", {}).get("optional", []))
                if "tools" not in op:
                    groups["missing"].add(actor)

        if "activities" not in plan or any(not ex.get("activities") for ex in plan.get("exercises", {}).values()):
            groups["missing"].add("student")
        if "checks" not in plan:
            groups["missing"].add("check")
        for step in scheduled(plan):
            collect_environment(step.get("actor", "student"), activity_operations(step))
        for check in plan.get("checks", []):
            collect_environment("check", check["operations"])
        cells = [names(groups[k], k in groups["missing"]) for k in ("staff", "student", "check", "optional")]
        environments.append(f"| {number} | " + " | ".join(cells) + " |")
        path = f"plan/{plan['id']}/plan.ncl"
        anchors = source_lines(root / path) if root else {}
        session = f"lectures/lecture-{number:02}/session.ncl"
        source = root.parents[1] / session if root else None
        steps = {step["id"] for step in plan.get("lecture", {}).get("activities", [])}
        lecture_lines = source_lines(source, steps) if source and source.is_file() else {}
        by_category = defaultdict(set)
        prior_gap = bool(incomplete)
        for use in uses:
            anchor = f"#L{anchors[use.source]}" if use.source in anchors else ""
            link = f"[W{number} · {use.source}](../plans/{path}{anchor})"
            if use.source.startswith("ACT@") and exercise_part(use.source) in plan.get("exercises", {}):
                link = f"[W{number} · {use.source}](../plans/plan/{plan['id']}/README.md#operations-and-tools)"
            elif root and not anchor and any(c["id"] == use.source for c in plan.get("checks", [])):
                link = f"[W{number} · {use.source}](../plans/plan/{plan['id']}/README.md#assessment-coverage)"
            elif use.source in lecture_lines and not anchor:
                link = f"[W{number} · {use.source}](../../{session}#L{lecture_lines[use.source]})"
            elif root and not anchor and any(a["id"] == use.source for a in plan.get("activities", [])):
                link = f"[W{number} · {use.source}](../plans/plan/{plan['id']}/README.md#activity-schedule)"
            ref = use.tool
            if use.category == "Evidence":
                other.append(f"- {link} — {use.operation} · {use.detail}")
                continue
            if ref is None:
                issue = (f"Missing tool selection for {use.operation}" if use.operation
                         else "Tested tools unknown")
                warnings.append(f"- {link} — {issue} ({use.category}).")
                if use.category == "Practised":
                    incomplete.add("Practised")
                continue
            if use.category in ("Assumed", *ASSESSMENT.values()) and (ref, use.level) not in practised:
                reason = ("Prior practice unknown" if "Practised" in incomplete
                          else "No prior practice")
                warnings.append(f"- {link} — {tools[ref]} ({use.category}). {reason}.")
            if use.category == "Practised":
                practised.add((ref, use.level))
            by_category[use.category].add(ref)
            detail = " · ".join(filter(None, (use.category, use.operation, use.detail)))
            evidence[ref].append(f"- {link} — {detail}")

        current = {u.tool for u in uses if u.tool}
        for ref in current:
            appearances[ref].append(number)
        new = current - seen
        count = "?"
        if not prior_gap and (new or not unknown):
            count = str(len(new)) + (" + ?" if unknown else "")
        cells = [f"[{number}](../plans/{path})", count, names(new, bool(unknown)),
                 names(current & seen, bool(unknown or (prior_gap and new)))]
        cells.extend(names(by_category[c], c in unknown) for c in CATEGORIES)
        weekly.append("| " + " | ".join(cells) + " |")
        seen.update(current)
        incomplete.update(unknown)

    columns = ("Week", "New interfaces", "First recorded", "Reused", *CATEGORIES)
    notice = generated_notice("render_tools.py",
                              "design/plans/plan/PLAN-*/plan.ncl",
                              "design/curriculum/competencies.ncl",
                              "design/competencies/cmp/*.ncl",
                              "wiki/wiki.ncl")
    lines = [
        notice, "", "# Planned tool exposure", "",
        "A dash means reviewed and empty. A question mark marks incomplete records.",
        "First recorded lists the earliest evidence available, even when earlier weeks are unknown.",
        "New interfaces counts distinct first exposures only when earlier coverage is complete.",
        "Reuse requires a positive record in an earlier week.",
        "Each level contributes every tool it declares. Legacy client bindings still appear for levels with empty lists.",
        "Week 1 Docker practice is conditional on installation. A shell lookup failure gives no Docker evidence. Individual practical checks sample students. They do not establish use by everyone.", "",
        "## Weekly summary", "",
        "| " + " | ".join(columns) + " |", "|" + " --- |" * len(columns), *weekly, "",
        "## Environment", "",
        "Lecture and lab operations now use level declarations. This legacy inventory cannot establish provisioning. Consult the delivery and exercise instructions.",
        "A service or wrapper may already be supplied. Private quiz solutions are excluded.",
        "Lecture summaries record exposure only. Environment use alone earns no learning credit.", "",
        "| Week | Staff | Students | Practical checks | Optional |", "| --- | --- | --- | --- | --- |",
        *environments, "", "## Practice checks, alternatives and tool-free evidence", "",
        "Practice checks do not count as individual samples. Tool-free levels require no interface. A legacy choice requires one client. Saved or supplied evidence requires no client for that performance.", "",
        *(other or ["None recorded."]), "",
        "## Selections and prerequisites", "",
        "Warnings look for earlier practice with the same interface and exact level. Quiz selections are private.",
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
        missing = "?" if incomplete else "—"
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
