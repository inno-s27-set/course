"""Generate student revision tables from public teaching opportunities."""
if not __package__:
    import _bootstrap

import argparse
from collections import defaultdict
from html import escape

from course_coverage import load_course
from format_views import format_page
from plans import CURRICULUM, generated_notice, operation_slug, qualify_activity
from render.render_scope import catalogue_link

OUTPUT = CURRICULUM.parents[1] / "students/revision.md"
ROLES = {
    "introduce": "Recall the meaning and purpose",
    "demonstrate": "Trace the demonstrated steps",
    "practise": "Review how you applied this",
}


def cell(value):
    return escape(" ".join(value.split()), quote=False).replace("|", "&#124;")


def material(item):
    folder = "competencies/cmp" if item.startswith("CMP:") else "wiki"
    prefix = "../design/" if item.startswith(("CMP:", "LVL@")) else ""
    return catalogue_link(item, folder, prefix).replace(f"[{item} · ", "[", 1)


def teaching_rows(plan, events):
    activities = {qualify_activity(plan, a): a for a in
                  plan.get("lecture", {}).get("activities", []) + plan.get("activities", [])}
    groups = defaultdict(dict)
    for event in events:
        at = event.at
        location = at["location"]
        if (at["plan"] != plan["id"] or event.unresolved or event.role not in ROLES
                or event.source.startswith("assessment/") or location not in ("lecture", "lab", "reading")):
            continue
        action = event.scope
        if not action and at["anchor"] in activities:
            activity = activities[at["anchor"]]
            if "operation" in at:
                slug = at["operation"]
                op = next((o for o in activity["operations"]
                           if slug in (o.get("id"), o.get("key"), operation_slug(o))), None) \
                    if isinstance(slug, str) else activity["operations"][slug - 1]
                action = op["action"] if op else ""
            else:
                action = activity["task"]
        groups[location, action or ROLES[event.role]][event.item] = None
    for (where, action), items in groups.items():
        links = ", ".join(map(material, items))
        yield f"| {where.capitalize()} | {links} | {cell(action)} |"


def render(course):
    plans = sorted(course.plans.values(), key=lambda p: p["week"])
    weeks = {p["key"]: p["week"] for p in plans}
    lines = [generated_notice("render_revision.py",
                              "design/plans/plan/PLAN-*/plan.ncl"), "", "# Weekly revision", "",
             "Use the rows that match what you covered in class or assigned reading.",
             "They combine planned activities and written materials. They add no homework.",
             "Within the 30 minutes for quiz preparation, include earlier weeks when listed.",
             "Try explaining how a change in the input would affect your observations.",
             "These are revision prompts. No particular topic or question is guaranteed.",
             "See the [quiz guide](quizzes.md) and "
             "[worked practice question](quizzes.md#practice-example-for-session-8).", ""]
    for plan in plans:
        week = plan["week"]
        lines.extend([f"## Week {week}", ""])
        if week == 1:
            lines.append("Quiz 1 in session 2 covers week 1 only.")
        elif week <= 9:
            earlier = ", ".join(f"[week {i}](#week-{i})" for i in range(1, week))
            lines.append(f"Quiz {week} in session {week + 1} draws four questions from "
                         f"week {week}’s lecture and lab and one from any earlier week ({earlier}).")
        else:
            lines.append("There is no further regular quiz.")
        rows = list(teaching_rows(plan, course.events))
        if week > 9:
            prior = ", ".join(f"[Week {weeks[k]}](#week-{weeks[k]})" for k in plan["requires"])
            focus = (plan.get("lecture") or plan["lab"])["focus"]
            rows.append(f"| Review | {prior} | {cell(focus)} |")
        lines.extend(["", "| Where | Material to revisit | Action to review |",
                      "| --- | --- | --- |", *rows, ""])
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    page = format_page(OUTPUT, render(load_course()))
    if args.check:
        if not OUTPUT.exists() or OUTPUT.read_text() != page:
            parser.error(f"Stale {OUTPUT}. Run render_revision.py")
    else:
        OUTPUT.write_text(page)


if __name__ == "__main__":
    main()
