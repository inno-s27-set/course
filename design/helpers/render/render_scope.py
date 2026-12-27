"""Generate the proposed scope review with Python 3.11+."""
if not __package__:
    import _bootstrap

import argparse
from posixpath import normpath
from typing import NamedTuple

from format_views import format_pages
from render.progression import progression, weekly_outcomes
from render.render_competency_records import generate as competency_records
from plans import scheduled_checks, check_format, knowledge_objectives, numbered_text
from plans import export_nickel, catalogue_levels, checkpoint_lines, check_levels, check_targets, competency_page, target_parts
from plans import catalogue_title as read_title
from plans import (wiki_catalog, wiki_readings, wiki_path, ACTIVITY_ROLES, CURRICULUM, HELPERS, heading_anchor, item_folder, operation_ref_for_step, ROUTINE, PLANS,
                   activity_operations, operation_learning, generated_notice, load_plans, scheduled, validate, validate_schedule)

HEADER = generated_notice("render_scope.py",
                          "design/plans/plan/PLAN-*/plan.ncl")


def problem_lines(owner):
    if "problem" not in owner:
        return []
    case = owner["problem"]
    return [f'> **Problem.** {case["context"]} {case["observed"]}',
            f'> {case["expected"]} {case["stakes"]}', ""]


def exercise_link(ref, record, brief="brief.md"):
    anchor = heading_anchor(ref)
    return f"[{ref} · {record['title']}]({brief}#{anchor})"


def summary(plan, prefix, *, sections=False):
    base = normpath(prefix + "..") + "/"
    path = "brief.md" if sections else f"{base}plans/plan/{plan['id']}/brief.md"
    brief = f"[Instructor brief]({path})"
    links = ", ".join(dict.fromkeys(
        exercise_link(ref, record, path) for ref, record in plan["exercises"].items()
    ))
    exercises = links or "No exercises linked yet"
    if sections:
        lines = ["### Teaching materials", "", f"- Implementation — {brief}",
                 f"- Lab exercises — {exercises}"]
    else:
        lines = [f"**Implementation** · {brief}", "", f"**Lab exercises** · {exercises}"]
    if "notes" in plan:
        topic = normpath(prefix + plan["notes"] + ".md")
        notes = f"[Topic notes]({topic}) · {plan.get('swp', '')}"
        lines.extend([f"- {notes}"] if sections else ["", notes])
    if plan.get("readings"):
        links = ", ".join(reading_link(ref, base) for ref in plan["readings"])
        lines.extend([f"- Wiki readings — {links}"] if sections else ["", f"**Wiki readings** · {links}"])
    lines.append("")
    if plan.get("question"):
        lines += [plan["question"], ""]
    lines += problem_lines(plan)
    for kind in ("lecture", "lab"):
        if kind not in plan:
            continue
        session = plan[kind]
        label = "Defense" if plan["key"] == "defense" else kind.title()
        budget = f" · {session['minutes']} min" if "minutes" in session else ""
        heading = f"{label}{budget}"
        lines += [f"## {heading}" if sections else f"**{heading}**", ""]
        lines += problem_lines(session)
        for activity in session.get("activities", []):
            lines += problem_lines(activity)
        if kind == "lab":
            for exercise in plan["exercises"].values():
                lines += problem_lines(exercise)
                for activity in exercise.get("activities", []):
                    lines += problem_lines(activity)
        if "focus" in session:
            lines += [session["focus"], ""]
        if session.get("routine"):
            lines += [f"Allow {session['routine-minutes']} minutes for the [shared routine]({prefix}scope.md#student-and-staff-time).", ""]
        if "tasks" in session:
            lines += [f"- {m} min — {task}" for m, task in session["tasks"]]
            lines.append("")
    for field, label in (("check", plan.get("level", "Check")), ("limit", "Depth limit")):
        if field in plan:
            if sections:
                heading = f"Check · {label}" if field == "check" and label != "Check" else label
                lines += [f"## {heading}", "", plan[field], ""]
            else:
                lines += [f"**{label}** — {plan[field]}", ""]
    return lines


def render(plans):
    validate(plans)
    sections = []
    contact = 0
    for plan in plans.values():
        contact += sum(plan.get(k, {}).get("minutes", 0) for k in ("lecture", "lab"))
        prior = ", ".join(str(plans[p]["week"]) for p in plan["requires"]) or "none"
        ident = plan["id"]
        sections.extend([
            f"## Week {plan['week']} — {plan['title']}", "",
            f"[{ident}](../plans/plan/{ident}/README.md) · {plan['status']} · Prerequisite weeks — {prior}", "",
            *summary(plan, ""),
        ])
    intro = (CURRICULUM / "scope-intro.template.md").read_text().format(
        routine=", ".join(f"{m} for {name}" for m, name in ROUTINE),
        contact_hours=contact / 60, reserve=81 - contact / 60 - 20 - 4.5,
    )
    notice = generated_notice("render_scope.py",
                              "design/plans/plan/PLAN-*/plan.ncl",
                              "design/curriculum/scope-intro.template.md")
    return notice + "\n\n" + intro + "\n" + "\n".join(sections)


def views(plans, root=PLANS):
    members = topic_memberships()
    output = {CURRICULUM / "scope.md": render(plans)}
    index = [HEADER, "", "# Teaching plans", "",
             "These drafts follow a vote from Python rules through HTTP and SQL to an individual investigation.",
             "See [Lecture Polls](../course-decisions/cdr/evaluate-lecture-polls.md) for the proposed teaching application.", "",
             "Review [planning completeness and rehearsal evidence](review.md) by week.",
             "Follow each instructor brief for exercise, setup and assessment requirements.",
             "Review [indicator progression](../curriculum/progression.md) across weeks. Edit lectures in their sessions and lab activities and checks in the [lab specifications](../labs/README.md#lab-owned-nickel-specifications).",
             "See [editing instructions](../helpers/README.md) and the [scope review](../curriculum/scope.md).", "",
             "| Week | Record | Title | Status | Lecture (min) | Lab or defense (min) | Implementation | Source |",
             "| ---: | --- | --- | --- | ---: | ---: | --- | --- |"]
    for plan in plans.values():
        number = plan["week"]
        ident = plan["id"]
        implementation = f"[Brief](plan/{ident}/brief.md)"
        lecture = plan.get("lecture", {}).get("minutes", "—")
        lab = plan.get("lab", {}).get("minutes", "—")
        session = f"lectures/lecture-{number:02}/session.ncl"
        if "lecture" in plan and (root.parents[1] / session).is_file():
            lecture = f"[{lecture}](../../{session})"
        title = plan["title"].replace("|", r"\|")
        index.append(f"| {number} | [{ident}](plan/{ident}/README.md) | {title} | {plan['status']} "
                     f"| {lecture} | {lab} | {implementation} | [Edit](plan/{ident}/plan.ncl) |")
        requires = [plans[key]["id"] for key in plan["requires"]]
        prior = ", ".join(f"[{ref}](../{ref}/README.md)" for ref in requires) or "none"
        edit = "[Edit plan](plan.ncl)"
        lines = [generated_notice("render_scope.py", f"design/plans/plan/{ident}/plan.ncl"), "",
                 f"# {ident} · {plan['title']}", "",
                 f"[Week {number}](../../README.md) · {edit}", "",
                 "## Overview", "", f"Prerequisites — {prior}", ""]
        if "quiz" in plan:
            lines.extend([f"Quiz — {plan['quiz']}", ""])
        if "activities" in plan:
            if plan.get("context"):
                lines.extend([plan["context"], ""])
            lines.extend([
                "See the [instructor guide](#instructor-guide), [operations and tools](#operations-and-tools), [weekly learning outcomes](#weekly-learning-outcomes) and [assessment coverage](#assessment-coverage).", "",
            ])
        lines.extend(summary(plan, "../../../curriculum/", sections=True))
        if "activities" in plan:
            lines.append(render_pilot(plan))
        elif plan.get("exercises"):
            lines.extend(["## Exercise checkpoints", ""])
            for exercise in plan["exercises"].values():
                lines.extend([f"### {exercise['title']}", "", *instructor_checkpoint(exercise), ""])
        if "activities" not in plan:
            lines.extend(standalone_checks(plan))
        output[root / "plan" / ident / "README.md"] = "\n".join(lines).rstrip() + "\n"
    output[root / "README.md"] = "\n".join(index) + "\n"
    knowledge = export_nickel(CURRICULUM / "knowledge.ncl")
    output[CURRICULUM / "progression.md"] = progression(plans, competency_records(check=True), knowledge)
    output[CURRICULUM / "topic-coverage.md"] = topic_coverage(plans, members)
    return output


def catalogue_title(ref, folder):
    return read_title(ref, folder, HELPERS.parent)


def catalogue_link(ref, folder, prefix="../../../"):
    if ref.startswith("LVL@"):
        if ref not in catalogue_levels():
            raise ValueError(f"Invalid level reference: {ref}")
        owner, level = target_parts(ref)
        title = catalogue_title(owner, item_folder(owner)).split(" · ", 1)[1]
        return f"[{ref} · {title} ({level})]({prefix}competencies/cmp/{competency_page(owner)})"
    path = wiki_path(ref) if folder == "wiki" else f"{folder}/{competency_page(ref)}"
    return f"[{catalogue_title(ref, folder)}]({prefix}{path})"


def item_links(refs):
    if (not isinstance(refs, list) or not refs or not all(isinstance(ref, str) for ref in refs)
            or len(set(refs)) != len(refs)):
        raise ValueError(f"Expected distinct teaching items: {refs}")
    links = []
    for ref in refs:
        folder = item_folder(ref)
        if not folder and not ref.startswith("LVL@"):
            raise ValueError(f"Invalid teaching item: {ref}")
        links.append(catalogue_link(ref, folder))
    return "<br>".join(links)


def reading_link(ref, prefix):
    entry = wiki_readings()[ref]
    return f"[{entry['title']}]({prefix}../wiki/{entry['page']})"


def topic_memberships():
    catalog = wiki_catalog()
    members = {}
    for topic in catalog["topics"]:
        refs = [ref for ref in topic["members"] if ref in catalog["course-terms"] and item_folder(ref)]
        if refs:
            members[topic["id"]] = refs
    return members


class TeachingRow(NamedTuple):
    source: str
    refs: list[str]
    anchor: str
    label: str
    column: str
    guidance: str
    operation: str = ""
    operation_index: int = 0


def teaching_rows(plan):
    rows = []

    def row(source, refs, anchor, label, column, guidance="", operation="", operation_index=0):
        item_links(refs)
        rows.append(TeachingRow(source, refs, anchor, label, column, guidance, operation, operation_index))

    lecture = plan.get("lecture", {})
    if "introduce" in lecture:
        row("Lecture", lecture["introduce"], "teaching-links",
            "Exposure", "introduce")
    for step in scheduled(plan):
        teaching = step.get("teaching", {})
        grouped = {}
        for ref, role in teaching.items():
            grouped.setdefault(role, []).append(ref)
        for role, refs in grouped.items():
            row(step["id"], refs, "instructor-guide", *ACTIVITY_ROLES[role])
        for number, op in enumerate(activity_operations(step), 1):
            for ref, role in operation_learning(op):
                label, column, guidance = ACTIVITY_ROLES[role]
                if role == "assume" and ref.startswith("LVL@") and op["role"] in ("guided", "independent"):
                    guidance = op["role"]
                    label += f" ({guidance})"
                row(step["id"], [ref], "operations-and-tools", f"{number}. {label}",
                    column, guidance, operation_ref_for_step(plan, step, op), number)
    for check in scheduled_checks(plan):
        items, levels = check_targets(check)
        if not items and not levels:
            continue
        guidance = check.get("guidance", "unknown")
        if guidance not in ("guided", "independent", "unknown"):
            raise ValueError(f"Invalid guidance for {check['id']}")
        label = check_format(check) if "operations" in check else "Demonstration"
        anchor = "overview" if check.get("kind") == "Quiz" else "assessment-coverage"
        row(check["id"], items + (levels or []), anchor,
            f"{label} ({guidance})", "assessment", guidance)
    return rows


def teaching_links(plan):
    rows = [f"| {row.source} | {row.label} | {item_links(row.refs)} |" for row in teaching_rows(plan)]
    if not rows:
        return []
    return ["## Teaching links", "",
            "Demonstrations show what a prompt asks for. Actual performance and help received can vary.",
            "See [topic coverage](../../../curriculum/topic-coverage.md) for reviewed gaps."
            if plan.get("reviewed-items") else "Unlisted items have unknown coverage.", "",
            "| Source | Role | Item |", "| --- | --- | --- |", *rows, ""]


def topic_coverage(plans, members):
    notice = generated_notice("render_scope.py",
                              "design/plans/plan/PLAN-*/plan.ncl",
                              "wiki/wiki.ncl")
    lines = [notice, "", "# Topic coverage by week", "",
             "Only explicit teaching links count. Topic membership and readings, including worked examples, provide no evidence of teaching.",
             "Unknown means the mapping is incomplete. Gap means the item was reviewed for that week and the role is absent.",
             "Assumptions give context only. Assessment shows what a prompt requests, without guaranteeing performance.", ""]
    mapped = {}
    totals = []
    unassigned = set()
    assigned = {ref for refs in members.values() for ref in refs}
    for plan in plans.values():
        number = plan["week"]
        reviewed = plan.get("reviewed-items", [])
        if "reviewed-items" in plan:
            item_links(reviewed)
        evidence = {ref: {} for ref in reviewed}
        path = f"../plans/plan/{plan['id']}/README.md"
        week = f"[Week {number}]({path})"
        timed_sources = set()
        for row in teaching_rows(plan):
            if row.column in ("introduce", "practice") and row.anchor != "teaching-links":
                timed_sources.add(row.source)
            destination = f"{path}#{row.anchor}" if "activities" in plan else f"../plans/plan/{plan['id']}/plan.ncl"
            link = f"[{row.source}]({destination})"
            if row.operation:
                link += f" · {row.operation}"
            if row.guidance:
                link += f" ({row.guidance})"
            for ref in row.refs:
                evidence.setdefault(ref, {}).setdefault(row.column, []).append(link)
        if not evidence:
            continue
        mapped[week] = evidence, reviewed
        unassigned.update(evidence.keys() - assigned)
        minutes = sum(step["minutes"] for step in scheduled(plan)
                      if step["id"] in timed_sources)
        totals.append(f"- {week} · {minutes} min")

    lines += ["## Activity time", "",
              "Each activity with an explicit item introduction or practice link counts once across all items and topics.",
              "Only timed activities count. Summary budgets and activities with only assumed prerequisites are excluded.", "",
              *totals, "", "Weeks omitted below have unknown coverage for every item.", ""]
    groups = [(reading_link(ref, "../"), members[ref]) for ref in sorted(members)]
    if unassigned:
        groups.append(("Other learning items", sorted(unassigned)))
    for title, refs in groups:
        lines += [f"## {title}", "",
                  "| Item | Week | Exposure | Practice | Assessment | Assumed by |",
                  "| --- | --- | --- | --- | --- | --- |"]
        for ref in refs:
            item = catalogue_link(ref, item_folder(ref), prefix="../")
            for week, (evidence, reviewed) in mapped.items():
                roles = evidence.get(ref, {})
                missing = "Gap" if ref in reviewed else "Unknown"
                cells = ["<br>".join(roles.get(key, [missing])) for key in
                         ("introduce", "practice", "assessment")]
                cells.append("<br>".join(roles.get("assume", ["—" if ref in reviewed else "Unknown"])))
                lines.append("| " + " | ".join([item, week, *cells]) + " |")
        lines.append("")
    return "\n".join(lines)


def operation_table(plan):
    lines = [
        "## Operations and tools", "",
        "Each row shows one expected path. Students may take another path. Results describe what to look for.",
        "Only tools identified in the pilot or its linked instructions are named.", "",
        "| Activity | Operations and tools |",
        "| --- | --- |",
    ]
    for step in scheduled(plan):
        links = []
        for op in activity_operations(step):
            tools = ", ".join(catalogue_link(ref, "wiki") for ref in op.get("tools", []))
            if not tools:
                tools = "No tools" if "tools" in op else "Tools unknown"
            label = ACTIVITY_ROLES[op["role"]][0]
            ref = operation_ref_for_step(plan, step, op)
            links.append(f"{ref} · {op['action']} {op['result']} ({label} · {tools})")
        detail = "<br>".join(links)
        lines.append(f"| {step['id']} | {detail} |")
    return lines


def table_row(*cells):
    """Keep multiline prompts and support in the cells of one Markdown row."""
    return "| " + " | ".join(" ".join(cell.splitlines()).replace("|", r"\|") for cell in cells) + " |"


def activity_table(steps, exercises):
    lines = [
        "| Minutes | Action and expected observation | Support and pilot notes |",
        "| ---: | --- | --- |",
    ]
    for step in steps:
        if step.get("actor") == "staff":
            label = "**Staff demonstration**"
        else:
            label = "**Student practice**"
        if "exercise" in step:
            ref = step["exercise"]
            label += " · " + exercise_link(ref, exercises[ref])
        action = f"{label} · {step['id']} — {step['task']}"
        support = step["support"]
        if step.get("requires"):
            action += "<br>After " + ", ".join(step["requires"])
        for field, title in (("decisions", "Student decisions"), ("results", "Expected results"),
                             ("supplied", "Supplied choices")):
            if field in step:
                detail = f"<br>**{title}** · " + (" · ".join(step[field]) or "None")
                if field == "supplied":
                    support += detail
                else:
                    action += detail
        lines.append(table_row(str(step["minutes"]), action, support))
    return [*lines, ""]


def instructor_check(question):
    lines = [f"**{check_format(question)}** · {question['id']} · Guidance · {question['guidance']}",
             "", "**Expected outcome**", "", question["expected"]]
    for field, title in (("ta-instructions", "TA instructions"), ("hint", "Hint on request"),
                         ("limitations", "Limitations")):
        if field in question:
            lines.extend(["", f"**{title}**", "", question[field]])
    lines.extend(["", "**One valid method**", "",
                  "Accept other methods, tools and orders that establish the expected outcome.", ""])
    for i, op in enumerate(question["operations"], 1):
        detail = f"{op['action']} {op['result']}"
        if objectives := [*knowledge_objectives(op), *op.get("competencies", [])]:
            detail += " · " + " · ".join(objectives)
        lines.append(numbered_text(i, detail))
    return lines


def standalone_checks(plan):
    lines = []
    for check in plan.get("checks", []):
        if "checkpoint" in check or "operations" not in check:
            continue
        if not lines:
            lines.extend(["## Standalone checks", ""])
        lines.extend([check["prompt"], "", *instructor_check(check), ""])
    return lines


def instructor_checkpoint(exercise):
    lines = checkpoint_lines(exercise)
    for i, question in enumerate(exercise.get("checkpoint", {}).get("checks", []), 1):
        if "operations" in question:
            lines.extend(["", f"**Question {i}**", "", *instructor_check(question)])
            continue
        evidence = " ".join(question["evidence"].splitlines())
        lines.extend(["", f"**Question {i} · Expected evidence** · {evidence}"])
        if "hint" in question:
            lines.extend(["", f"**Suggested hint** · {question['hint']}"])
    return lines


def render_pilot(pilot):
    validate_schedule(pilot)
    activities, checks = pilot["activities"], pilot["checks"]
    totals = [minutes for minutes, _ in pilot["lab"]["tasks"]]
    timing = f"Allow {sum(totals)} minutes for the {len(totals)} exercises."
    if pilot["lab"].get("routine"):
        routine = pilot["lab"]["routine-minutes"]
        timing = (f"The {pilot['lab']['minutes']}-minute lab includes {sum(totals)} minutes "
                  f"for the {len(totals)} exercises and {routine} minutes for the shared routine.")

    lines = [
        "## Curriculum inventory", "",
        pilot.get("background", ""),
        pilot.get("materials", ""), pilot.get("help", ""), "",
        *weekly_outcomes(pilot),
        "## Instructor guide", "",
        pilot.get("instructions", ""),
        timing,
        pilot.get("support-notes", ""), "",
    ]
    lecture = pilot.get("lecture", {})
    if lecture.get("activities"):
        lines.extend([f"### Lecture activities · {lecture['minutes']} minutes", "",
                      *activity_table(lecture["activities"], pilot["exercises"])])
    elif "activities" in lecture:
        lines.extend(["No individual lecture activities scheduled.", ""])
    for ref, exercise in pilot["exercises"].items():
        title = exercise["title"]
        minutes = exercise["minutes"]
        steps = [a for a in activities if a["exercise"] == ref]
        lines.extend([f"### {title} · {minutes} minutes", ""])
        if steps:
            lines.extend(activity_table(steps, pilot["exercises"]))
        else:
            lines.extend(["Draft exercise. Activities have yet to be defined.", ""])
        guidance = exercise.get("instructor")
        if isinstance(guidance, dict):
            lines.extend(["**Exercise criteria**", ""])
            lines.extend(f"- {criterion}" for criterion in guidance["evidence"])
            lines.append("")
            if guidance.get("notes"):
                lines.extend([guidance["notes"], ""])
        lines.extend(["**Exercise checkpoint**", "", *instructor_checkpoint(exercise), ""])
    lines.extend([
        *standalone_checks(pilot),
        *teaching_links(pilot),
        *operation_table(pilot), "",
        "## Assessment coverage", "",
        pilot.get("assessment-notes", ""), "",
        "Levels describe what the prompt can reveal. Individual attainment depends on the response and help received.", "",
        "| Check | What to check | Guidance and limits | Indicator levels |",
        "| --- | --- | --- | --- |",
    ])
    for c in checks:
        limits = " · ".join(filter(None, [c.get("guidance"), c.get("limitations", c.get("limit"))]))
        cells = [f"{check_format(c)} · {c['id']}", c.get("expected", c.get("evidence")),
                 limits, check_levels(c)]
        lines.append(table_row(*cells))
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if the view is stale")
    args = parser.parse_args()
    for view, result in format_pages(views(load_plans())).items():
        if args.check:
            if not view.exists() or view.read_text() != result:
                parser.error(f"Stale {view}. Regenerate with uv run python design/helpers/render/render_scope.py")
        else:
            view.write_text(result)
