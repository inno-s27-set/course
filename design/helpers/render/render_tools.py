"""Generate the weekly tool exposure review with Python 3.11+."""
if not __package__:
    import _bootstrap

import argparse
from collections import defaultdict
from dataclasses import dataclass
import re

from format_views import format_pages
from plans import (CURRICULUM, HELPERS, PLANS, activity_operations, course_terms, exercise_ends, exercise_part, generated_notice, load_plans,
                   tool_claims, validate_targets, load_registry, operation_ref_for_step, scheduled, validate_operation, wiki_path)
from render.render_competencies import load_competencies

OUTPUT = CURRICULUM / "tools.md"
VIEW = CURRICULUM.parent / "views/tools.md"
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

    def record_operation(op, source, operation, guidance, category=None):
        for claim in tool_claims(op, registry):
            role = {"requires": "Assumed", "introduces": "Demonstrated",
                    "practises": "Practised", "assesses": category}[claim.relationship]
            context = f"{claim.relationship} {claim.level}"
            if claim.tool is None or category == "Practice check":
                name = tools[claim.tool] if claim.tool else "tool-free"
                uses.append(Use("Evidence", None, source, " · ".join(filter(None, (
                    role, guidance, context, name))), operation, claim.level))
            else:
                uses.append(Use(role, claim.tool, source, f"{guidance} · {context}",
                                operation, claim.level))

    def record_assessment(check, category, detail):
        operations = check.get("operations", [])
        for op in operations:
            if "tools" in op:
                raise ValueError(f"Invalid solution operation at {check['id']}")
            validate_targets(op, registry)
        if not operations:
            uses.append(Use(category, None, check["id"]))
            unknown.add(category)
        # Private solutions expose completeness only, regardless of the tools involved.
        if category != "Quiz":
            for op in operations:
                record_operation(op, check["id"], op["id"], f"{detail} · student", category)

    for question in plan.get("quiz-questions", []):
        record_assessment(question, "Quiz", f"Proposed, {question['guidance']}")

    def assess(checkpoint):
        for check in checks.pop(checkpoint, []):
            key = check["id"]
            status, kind = profiles[key]
            if kind in ASSESSMENT:
                guidance = check.get("guidance", "guidance unknown")
                record_assessment(check, ASSESSMENT[kind], f"{status}, {guidance}")
            elif kind == "Practice":
                record_assessment(check, "Practice check", f"{status}, {check.get('guidance', 'guidance unknown')}")
            elif any(c.relationship == "assesses" and c.tool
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
            actor = activity.get("actor", "student")
            role = op["role"]
            guidance = "guidance unknown" if role == "practise" else role
            detail = f"{guidance} · {actor}" if role in ("guided", "independent", "practise") else actor
            operation = f"{operation_ref_for_step(plan, activity, op)} · {' '.join(op['action'].splitlines())}"
            record_operation(op, activity["id"], operation, detail)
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


def instructor_view(notice, tools, appearances, weeks, warnings):
    """Summarize the same public occurrences as the matrix, grouped by week."""
    first = defaultdict(list)
    singles = []
    for ref, numbers in appearances.items():
        first[numbers[0]].append(tools[ref])
        if len(numbers) == 1:
            singles.append(f"[{tools[ref]}](#week-{numbers[0]})")
    peak = max(map(len, first.values()), default=0)
    lines = [notice, "", "# When do students encounter and reuse each tool?", "",
             "## Where to review the schedule", ""]
    for number, names in sorted(first.items()):
        if len(names) == peak:
            lines.append(f"- **Largest group of first exposures** · [Week {number}](#week-{number}) · {peak} · {', '.join(sorted(names))}")
    lines.extend(["- **No later mapped use** · " + (", ".join(sorted(singles)) or "None recorded."), "",
                  "Compare the [tool matrix](../curriculum/tools.md#tool-matrix) for later weeks. "
                  "Missing records can hide earlier exposure or later reuse.",
                  "Check [Lab 0 setup](../curriculum/weeks.md#lab-0-and-the-first-meeting) and "
                  "[staff provisioning](../delivery/lab-lifecycle.md#environment-responsibilities) separately. "
                  "Installing software or supplying a VM alone earns no practice credit.",
                  "Week 1 Docker practice depends on installation. A failed shell lookup gives no Docker evidence.", "",
                  "## Weekly exposure", "",
                  "Each tool counts once per week. The New column counts first records only when all earlier weeks have complete coverage. "
                  "Reuse requires a positive earlier record, even across gaps. A question mark marks incomplete evidence. "
                  "A dash means no public claim in that category. Private quiz solutions contribute no tool names.", "",
                  "| Week | New | First recorded | Reused | Practised | Individual practical |",
                  "| --- | --- | --- | --- | --- | --- |"])
    for number, cells, _ in weeks:
        lines.append(f"| [{number}](#week-{number}) | " + " | ".join(cells) + " |")
    lines.extend(["", "## How to read the operations", "",
                  "Mentions and demonstrations record exposure. Assumptions require a performance. "
                  "Practice describes a planned student attempt. Each performance contributes the tools on its exact level. "
                  "A tool-free level explicitly requires no interface. An operation without a level makes no tool claim.",
                  "Practice checks are optional. Individual practical checks sample students. "
                  "See the [assessment review](assessment.md) for eligibility and unresolved targets.", "",
                  "### Assumptions and checks without earlier practice at the same level", "",
                  *(warnings or ["No warnings in the mapped operations."])])
    for number, _, details in weeks:
        lines.extend(["", f"## Week {number}", "", *details])
    return "\n".join(lines) + "\n"


def reports(plans, data, root=None):
    tools = inventory()
    weekly, warnings, other = [], [], []
    weeks = []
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
        details = [f"[Weekly evidence](../plans/plan/{plan['id']}/evidence.md)", ""]
        if unknown:
            details.extend(["Incomplete coverage · " + ", ".join(sorted(unknown)), ""])
        if any("review-gap" in op for quiz in plan.get("quiz-questions", []) for op in quiz.get("operations", [])):
            details.extend(["Quiz target mapping needs review.", ""])
        if number != (weeks[-1][0] + 1 if weeks else 1):
            incomplete.update(CATEGORIES)
        prior_gap = bool(incomplete)
        for use in uses:
            anchor = f"#L{anchors[use.source]}" if use.source in anchors else ""
            link = f"[W{number} · {use.source}](../plans/{path}{anchor})"
            if use.source.startswith("ACT@") and exercise_part(use.source) in plan.get("exercises", {}):
                link = f"[W{number} · {use.source}](../plans/plan/{plan['id']}/evidence.md#operations-and-tools)"
            elif root and not anchor and any(c["id"] == use.source for c in plan.get("checks", [])):
                link = f"[W{number} · {use.source}](../plans/plan/{plan['id']}/evidence.md#assessment-coverage)"
            elif use.source in lecture_lines and not anchor:
                link = f"[W{number} · {use.source}](../../{session}#L{lecture_lines[use.source]})"
            elif root and not anchor and any(a["id"] == use.source for a in plan.get("activities", [])):
                link = f"[W{number} · {use.source}](../plans/plan/{plan['id']}/activities.md#activity-schedule)"
            ref = use.tool
            if use.category == "Evidence":
                other.append(f"- {link} — {use.operation} · {use.detail}")
                details.append(other[-1])
                continue
            if ref is None:
                warnings.append(f"- {link} — Tested tools unknown ({use.category}).")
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
            details.append(f"- **{tools[ref]}** · {link} — {detail}")

        current = {u.tool for u in uses if u.tool}
        for ref in current:
            appearances[ref].append(number)
        new = current - seen
        count = "?"
        if not prior_gap and (new or not unknown):
            count = str(len(new)) + (" + ?" if unknown else "")
        cells = [f"[{number}](../plans/{path})", count, names(new, bool(unknown)),
                 names(current & seen, bool(unknown or (prior_gap and new)))]
        categories = {c: names(by_category[c], c in unknown) for c in CATEGORIES}
        cells.extend(categories.values())
        weekly.append("| " + " | ".join(cells) + " |")
        weeks.append((number, [*cells[1:4], categories["Practised"], categories["Individual practical"]], details))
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
        "Each exact level contributes every tool it declares. Lecture summaries record exposure only. Provisioning earns no learning credit.",
        "Week 1 Docker practice is conditional on installation. A shell lookup failure gives no Docker evidence. Individual practical checks sample students. They do not establish use by everyone.", "",
        "## Weekly summary", "",
        "| " + " | ".join(columns) + " |", "|" + " --- |" * len(columns), *weekly, "",
        "## Practice checks and tool-free evidence", "",
        "Practice checks do not count as individual samples. Tool-free levels require no interface.", "",
        *(other or ["None recorded."]), "",
        "## Checks and prerequisites", "",
        "Warnings look for earlier practice with the same interface and exact level. Quiz solutions are private.",
        "Exercise questions follow the final operation in their exercise. Quizzes take place before the week’s activities.", "",
        *(warnings or ["No warnings."]), "",
        "## Tool matrix", "",
        "One recorded week means a single known appearance. Further uses may be missing.", "",
        "| Tool | First recorded | Later weeks | Recorded weeks |",
        "| --- | --- | --- | --- |",
    ]
    anchors = {ref: "tool-" + ref.rsplit("//", 1)[-1] for ref in tools}
    for ref, name in tools.items():
        recorded = appearances.get(ref, [])
        links = [f"[W{n}](#{anchors[ref]})" for n in recorded]
        missing = "?" if incomplete else "—"
        first = links[0] if links else missing
        later = ", ".join(links[1:]) or missing
        lines.append(f"| [{name}](../{wiki_path(ref)}) | {first} | {later} | {len(recorded)} |")
    lines += ["", "## Evidence"]
    for ref in sorted(evidence):
        lines += ["", f'<a id="{anchors[ref]}"></a>', "", f"### {tools[ref]}", "", *evidence[ref]]
    return "\n".join(lines) + "\n", instructor_view(notice, tools, appearances, weeks, warnings)


def render(plans, data, root=None):
    return reports(plans, data, root)[0]


def generate(output, check, view=None):
    plans = load_plans()
    matrix, review = reports(plans, load_competencies(), PLANS)
    pages = {output: matrix}
    if view is not None:
        pages[view] = review
    for path, result in format_pages(pages).items():
        if check:
            if not path.exists() or path.read_text() != result:
                raise ValueError(f"Stale {path}. Regenerate with uv run python design/helpers/render/render_tools.py")
        else:
            path.write_text(result)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if the view is stale")
    args = parser.parse_args()
    try:
        generate(OUTPUT, args.check, VIEW)
    except ValueError as error:
        parser.error(str(error))
