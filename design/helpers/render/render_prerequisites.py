"""Trace lab entry requirements and activity assumptions against scheduled evidence."""
if not __package__:
    import _bootstrap

import argparse
from collections import defaultdict
from typing import NamedTuple

from format_views import format_page
from plans import (CURRICULUM, activity_ref, activity_slug, entry_requirements, exercise_ends, exercise_part,
                   exercise_ref, generated_notice, item_folder, lecture_activity_ref, load_plans, scheduled_checks)
from render.progression import weekly_section
from render.render_scope import catalogue_link, teaching_rows


class Event(NamedTuple):
    week: int
    order: int | None
    source: str
    role: str
    guidance: str = ""
    operation: str = ""
    operation_index: int = 0

    def describe(self):
        position = f"#{self.order}" if self.order is not None else "order unknown"
        detail = f" ({self.guidance})" if self.guidance else ""
        source = self.source
        if self.operation:
            source += f" · {self.operation}"
        if self.role == "assessment":
            anchor = "overview" if source.startswith("CHECK@QUIZ-") else "assessment-coverage"
            source = f"[{source}](../plans/plan/PLAN-{self.week:02}/{weekly_section(anchor)}#{anchor})"
        return f"W{self.week} {position} · {source} · {self.role}{detail}"


def lab_steps(plan, index):
    """Trace each exercise in the recommended teaching order."""
    lab = f"LAB-{plan['week']:02}"
    steps = []
    entries = []
    for key in sorted(index[lab]["exercises"]):
        scope = exercise_ref(lab, key)
        exercise = index[scope]
        entries.append((len(steps), scope, entry_requirements(exercise.get("activities", []))))
        for step in exercise.get("activities", []):
            steps.append(dict(step, exercise=scope, id=activity_ref(scope, activity_slug(step))))
    return steps, entries


def lab_indexes(plans):
    return {p["week"]: {p["lab"]["id"]: p["lab"], **p["exercises"]}
            for p in plans.values() if "id" in p.get("lab", {})}


def trace(plans, labs):
    evidence = defaultdict(list)
    needs = {}
    reviewed = set()
    for plan in plans.values():
        week = plan["week"]
        index = labs.get(week)
        if index is None and "lab" in plan:
            reviewed.clear()
        elif week == 1:
            reviewed = set(plan.get("reviewed-items", []))
        else:
            reviewed.intersection_update(plan.get("reviewed-items", []))
        steps, entries = lab_steps(plan, index) if index else ([], [])
        lecture = plan.get("lecture", {}).get("activities", [])
        order = {step["id"]: i for i, step in enumerate(lecture + steps, 1)}
        ends = exercise_ends(lecture + steps)
        lecture_ids = {step["id"] for step in lecture}
        for offset, scope, items in entries:
            for item in items:
                use = Event(week, len(lecture) + offset + 1, scope, "entry")
                needs[item, use] = item in reviewed

        checks = {check["id"]: check for check in scheduled_checks(plan)}
        for row in teaching_rows(dict(plan, activities=steps)):
            source = row.source
            if source in checks:
                checkpoint = checks[source].get("checkpoint", "")
                position = ends[checkpoint] + 1 if checkpoint in ends else None
                if row.column == "assume" and position is None:
                    position = 0
            else:
                position = 0 if source == "Lecture" else order[source]
                if source in lecture_ids:
                    source = lecture_activity_ref(plan.get("id", f"PLAN-{week:02}"), source)
            event = Event(week, position, source, row.column, row.guidance, row.operation, row.operation_index)
            for item in row.refs:
                evidence[item].append(event)
                if row.column == "assume":
                    needs[item, event] = item in reviewed

    for (item, use), complete in sorted(needs.items(), key=lambda pair: pair[0][1]):
        events = evidence[item]
        # A sibling exercise may be skipped even when it appears earlier in the lab.
        scope = exercise_part(use.source)
        teaching = [e for e in events if e.role in ("introduce", "practice")
                    and (e.week != use.week or exercise_part(e.source) is None
                         or (scope is not None and exercise_part(e.source) == scope))]
        if any(e.week < use.week or (
                e.week == use.week and (e.order < use.order or (
                    e.order == use.order and 0 < e.operation_index < use.operation_index))
                and not (e.order == 0 and use.source.startswith("ACT@"))
        ) for e in teaching):
            status = "Covered"
        elif any((e.week, e.order, e.operation_index) >= (use.week, use.order, use.operation_index) for e in teaching):
            status = "Late" if complete else "Late in mapped activities (earlier coverage unknown)"
        else:
            status = "Missing" if complete and not teaching else "Unknown"
        yield item, use, status, events


def render(plans, labs):
    notice = generated_notice("render_prerequisites.py",
                              "design/plans/plan/PLAN-*/plan.ncl",
                              "labs/lab-*/lab/lab.ncl")
    lines = [
        notice, "", "# Exercise prerequisites", "",
        "Entry requirements apply before the first exercise activity. Assumptions apply at the named step.",
        "Numbers follow lecture then lab order within each week. #0 denotes a lecture summary.",
        "Only earlier planned introduction or practice counts, including earlier operations in the same activity. Covered does not establish proficiency.",
        "Practice in another exercise of the same lab is shown for context and cannot satisfy entry requirements.",
        "Missing requires an explicit item review in every week through use. Otherwise absence is unknown.",
        "Checks show only explicitly sampled items. A checkpoint follows the last operation of the numbered activity.",
        "A dash means no mapped evidence. See [topic coverage](topic-coverage.md) for the weekly context.", "",
        "| Item | Needed at | Prior teaching | Introduction and practice | Checks |",
        "| --- | --- | --- | --- | --- |",
    ]
    for item, use, status, events in trace(plans, labs):
        link = catalogue_link(item, item_folder(item), "../")
        if item.startswith("CMP:"):
            link += " (proficiency unresolved)"
        teaching = [e.describe() for e in events if e.role in ("introduce", "practice")]
        checks = [e.describe() for e in events if e.role == "assessment"]
        lines.append(f"| {link} | {use.describe()} | {status} | {'<br>'.join(teaching) or '—'} | {'<br>'.join(checks) or '—'} |")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if the review is stale")
    args = parser.parse_args()
    try:
        plans = load_plans()
    except ValueError as error:
        parser.error(str(error))
    labs = lab_indexes(plans)
    path = CURRICULUM / "prerequisites.md"
    result = format_page(path, render(plans, labs))
    if args.check:
        if not path.exists() or path.read_text() != result:
            parser.error(f"Stale {path}. Run render_prerequisites.py")
    else:
        path.write_text(result)
