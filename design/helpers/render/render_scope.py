"""Generate the proposed scope review with Python 3.11+."""
if not __package__:
    import _bootstrap

import argparse
from posixpath import normpath

from course_evidence import CourseEvidence, teaching_rows, topic_memberships
from format_views import format_pages
from render.progression_view import progression_view
from render.progression import weekly_section, knowledge_page, progression, weekly_outcomes
from render.weekly_intent import weekly_review
from plans import assessed_levels, check_format, knowledge_objectives, numbered_text
from plans import catalogue_levels, checkpoint_lines, check_levels, competency_page, target_parts
from plans import catalogue_title as read_title
from plans import (wiki_readings, wiki_path, ACTIVITY_ROLES, CURRICULUM, HELPERS, heading_anchor, item_folder, operation_ref_for_step, ROUTINE, PLANS,
                   activity_operations, operation_tools, generated_notice, load_plans, scheduled, validate, validate_schedule)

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


def session_heading(label, session):
    budget = f" · {session['minutes']} minutes" if "minutes" in session else ""
    return f"{label} activities{budget}"


def summary(plan, prefix, *, sections=False):
    base = normpath(prefix + "..") + "/"
    path = "brief.md" if sections else f"{base}plans/plan/{plan['id']}/brief.md"
    brief = f"[Instructor brief]({path})"
    links = ", ".join(dict.fromkeys(
        exercise_link(ref, record, path) for ref, record in plan["exercises"].items()
    ))
    exercises = links or "No exercises linked yet"
    if sections:
        lines = ["### Teaching materials", "", f"- Implementation — {brief}"]
        if plan["week"] <= 10 and "lecture" in plan:
            lines.append(f"- [Lecture session]({base}../lectures/lecture-{plan['week']:02}/session.ncl)")
        if links:
            lines.append(f"- Lab exercises — {exercises}")
    else:
        lines = [f"**Implementation** · {brief}", "", f"**Lab exercises** · {exercises}"]
    if plan.get("exercises"):
        guide = f"[Private TA guide]({base}../labs/lab-{plan['week']:02}/TA.md)"
        lines.extend([f"- {guide}"] if sections else ["", guide])
    reference = plan.get("exam-reference")
    if reference:
        notes = f"[Exam instructions]({base}{reference})"
        lines.extend([f"- {notes}"] if sections else ["", notes])
    if plan.get("readings"):
        links = ", ".join(reading_link(ref, base) for ref in plan["readings"])
        lines.extend([f"- Wiki readings — {links}"] if sections else ["", f"**Wiki readings** · {links}"])
    lines.append("")
    lines += problem_lines(plan)
    for kind in ("lecture", "lab"):
        if kind not in plan:
            continue
        session = plan[kind]
        label = "Defense" if plan["key"] == "defense" else kind.title()
        budget = f" · {session['minutes']} min" if "minutes" in session else ""
        heading = f"{label}{budget}"
        lines += [f"## {heading}" if sections else f"**{heading}**", ""]
        if sections:
            anchor = heading_anchor(session_heading(label, session))
            lines += [f"[Run the {label.lower()}](activities.md#{anchor})", ""]
        if session.get("question"):
            lines += [session["question"], ""]
        lines += problem_lines(session)
        for activity in session.get("activities", []):
            lines += problem_lines(activity)
        if kind == "lab":
            for exercise in plan["exercises"].values():
                lines += problem_lines(exercise)
        if "focus" in session and (not sections or not (session.get("problem") or session.get("activities"))):
            lines += [session["focus"], ""]
        if session.get("routine"):
            lines += [f"Allow {session['routine-minutes']} minutes for the [shared routine]({prefix}scope.md#student-and-staff-time).", ""]
        if "tasks" in session and not (sections and plan["exercises"]):
            lines += [f"- {m} min — {task}" for m, task in session["tasks"]]
            lines.append("")
    if not sections:
        scope = plan.get("outcomes", {}).get("expected", {}).get("scope")
        if scope:
            lines += ["**Expected scope**", "", scope, ""]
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
            f"## Week {plan['week']}", "",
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


def schedule_row(plan, plans):
    folder = f"../plans/plan/{plan['id']}"
    lecture = plan.get("lecture", {})
    lab = plan.get("lab", {})
    defense = plan["key"] == "defense"
    problem = lecture.get("question")
    if not problem:
        owners = [plan, lecture, *lecture.get("activities", []), lab, *plan["exercises"].values()]
        problem = next((owner["problem"]["observed"] for owner in owners if "problem" in owner),
                       lab.get("focus") if defense else None)

    def session_link(label, session):
        anchor = heading_anchor(session_heading(label, session))
        budget = f" · {session['minutes']} min" if "minutes" in session else " · time undecided"
        return f"[{label}{budget}]({folder}/activities.md#{anchor})"

    lecture_cell = "—" if defense else "Undecided"
    if "lecture" in plan:
        focus, stop, _ = lecture.get("focus", "").partition(". ")
        if stop:
            focus += "."
        lecture_cell = session_link("Lecture", lecture) + (f" · {focus}" if focus else "")
    lab_cell = "Undecided"
    if "lab" in plan:
        lab_cell = session_link("Defense" if defense else "Lab", lab)
        if plan["exercises"]:
            lab_cell += " · " + " · ".join(ex["title"] for ex in plan["exercises"].values())
    scope = plan.get("outcomes", {}).get("expected", {}).get("scope") or "Scope undecided."
    checks = []
    if "quiz" in plan:
        checks.append(plan["quiz"])
    count = len(plan.get("checks", []))
    if count:
        checks.append(f"{count} lab check" + ("s" if count != 1 else ""))
    else:
        checks.append("Individual defense" if defense else "No lab checks mapped yet")
    prior = ", ".join(f"[Week {plans[key]['week']}](../plans/plan/{plans[key]['id']}/README.md)"
                      for key in plan["requires"])
    return table_row(
        f"[Week {plan['week']}]({folder}/README.md) · {plan['status']} · [Brief]({folder}/brief.md)",
        problem or "Undecided", lecture_cell, lab_cell,
        f"{scope.splitlines()[0]} [Evidence]({folder}/evidence.md)",
        f"[{' · '.join(checks)}]({folder}/README.md#key-checks)", prior or "None",
    )


def schedule(plans):
    return "\n".join([
        HEADER, "", "# Proposed course schedule", "",
        "Before Week 1, use the [Lab 0 checklist](../curriculum/weeks.md#lab-0-and-the-first-meeting).",
        "This preparation counts toward Week 1 independent work and has no separate session.", "",
        "Open a week for the full outcomes and checks. Session links lead to the activities.",
        "Prerequisites list the earlier weeks required directly by each plan.", "",
        "| Week and status | Motivating problem | Lecture | Lab or defense | First intended outcome | Checks | Prerequisites |",
        "| --- | --- | --- | --- | --- | --- | --- |",
        *(schedule_row(plan, plans) for plan in plans.values()), "",
    ])


def views(plans, root=PLANS):
    evidence = CourseEvidence(plans)
    output = {CURRICULUM / "scope.md": render(plans)}
    # Validate detailed schedules before resolving evidence against their positions.
    for plan in plans.values():
        if "activities" in plan:
            validate_schedule(plan)
    course = evidence.weekly
    index = [HEADER, "", "# Teaching plans", "",
             "These drafts follow a vote from Python rules through HTTP and SQL to an individual investigation.",
             "See [Lecture Polls](../course-decisions/cdr/evaluate-lecture-polls.md) for the proposed teaching application.", "",
             "Follow the [course schedule](../views/schedule.md) for session topics, outcomes and prerequisites.",
             "Open a week for its overview, activities and evidence. Use the brief for setup and verification.",
             "Check [weekly readiness](../views/readiness.md) and the [validation questions](../checks.md) before teaching.",
             "Use the [instructor findings](../views/README.md) to compare delivery with [curriculum intent](../curriculum/README.md).",
             "Consult [assessment policy](../assessment/assessment.md) for passing rules and [student revision](../revision.md) for quiz preparation.", "",
             "Edit lectures in their sessions and lab activities and checks in the [lab specifications](../labs/README.md#lab-owned-nickel-specifications).",
             "See the [teaching plan editing guide](../helpers/README.md#edit-a-teaching-plan).", "",
             "| Week | Record | Status | Lecture (min) | Lab or defense (min) | Implementation | Source |",
             "| ---: | --- | --- | ---: | ---: | --- | --- |"]
    for plan in plans.values():
        number = plan["week"]
        ident = plan["id"]
        implementation = f"[Brief](plan/{ident}/brief.md)"
        lecture = plan.get("lecture", {}).get("minutes", "—")
        lab = plan.get("lab", {}).get("minutes", "—")
        session = f"lectures/lecture-{number:02}/session.ncl"
        if "lecture" in plan and (root.parents[1] / session).is_file():
            lecture = f"[{lecture}](../../{session})"
        index.append(f"| {number} | [{ident}](plan/{ident}/README.md) | {plan['status']} "
                     f"| {lecture} | {lab} | {implementation} | [Edit](plan/{ident}/plan.ncl) |")
        requires = [plans[key]["id"] for key in plan["requires"]]
        prior = ", ".join(f"[{ref}](../{ref}/README.md)" for ref in requires) or "none"
        folder = root / "plan" / ident
        for name, lines in weekly_pages(plan, prior, course).items():
            output[folder / name] = "\n".join(lines).rstrip() + "\n"
    output[root.parent / "views/schedule.md"] = schedule(plans)
    output[root.parent / "views/progression.md"] = progression_view(evidence)
    output[root / "README.md"] = "\n".join(index) + "\n"
    output[CURRICULUM / "knowledge.md"] = knowledge_page(evidence.knowledge)
    output[CURRICULUM / "progression.md"] = progression(
        plans, evidence.records, evidence.knowledge, course=evidence.scheduled)
    output[CURRICULUM / "topic-coverage.md"] = topic_coverage(plans, evidence.members, snapshot=evidence)
    return output


def weekly_pages(plan, prior, course):
    ident, number = plan["id"], plan["week"]
    notice = generated_notice("render_scope.py", f"design/plans/plan/{ident}/plan.ncl")
    title = f"# {ident} · Week {number}"
    nav = ("[Overview](README.md) · [Activities](activities.md) · [Evidence](evidence.md) · "
           "[Instructor brief](brief.md) · [Edit plan](plan.ncl)")
    overview = [notice, "", title, "", f"[Week {number}](../../README.md) · {nav}", "",
                "## Overview", "", f"Prerequisites — {prior}", ""]
    if plan.get("context"):
        overview.extend([plan["context"], ""])
    if plan["key"] == "setup":
        overview.extend(["Use the proposed [Lab 0 checklist](../../../curriculum/weeks.md#lab-0-and-the-first-meeting) "
                         "for Git, Nix and Docker. Ask students to bring their first unresolved error.", ""])
    for row in plan.get("inputs", {}).get("assumed", {}).get("background", []):
        overview.extend([row["scope"], ""])
    overview.extend(["[Entry assumptions](evidence.md#assumed-on-entry) · "
                     "[Preparation before use](evidence.md#preparation-before-use)", "",
                     "### Intended outcomes", "",
                     plan.get("outcomes", {}).get("expected", {}).get("scope") or "Scope undecided.", "",
                     "### Key checks", ""])
    if "quiz" in plan:
        overview.extend([f"Quiz — {plan['quiz']}", ""])
    for check in plan.get("checks", []):
        ref = check["id"]
        overview.append(f"- [{ref}](activities.md#{heading_anchor(ref)}) · {check_format(check)} "
                        f"({check.get('guidance', 'unknown')})")
    if not plan.get("checks"):
        overview.append("[Individual defense](activities.md#activity-schedule)" if plan["key"] == "defense"
                        else "No lab checks mapped yet.")
    overview.extend(["", *summary(plan, "../../../curriculum/", sections=True)])

    activities = [notice, "", title + " · Activities", "", nav, "", *activity_schedule(plan)]
    evidence = [notice, "", title + " · Evidence", "", nav, "", *weekly_review(plan, course),
                *evidence_tables(plan)]
    # Existing bookmarks land next to the link to the relocated section.
    overview.extend(["## Section links", ""])
    for filename, lines in (("activities.md", activities), ("evidence.md", evidence)):
        for line in lines:
            if line.startswith("## "):
                label = line[3:]
                anchor = heading_anchor(label)
                overview.append(f'- <a id="{anchor}"></a>[{label}]({filename}#{anchor})')
    return {"README.md": overview, "activities.md": activities, "evidence.md": evidence}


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


def teaching_links(plan):
    rows = [f"| {row.source} | {row.label} | {item_links(row.refs)} |" for row in teaching_rows(plan)]
    if not rows:
        return []
    return ["## Teaching links", "",
            "Demonstrations show what a prompt asks for. Actual performance and help received can vary.",
            "See [topic coverage](../../../curriculum/topic-coverage.md) for reviewed gaps."
            if plan.get("reviewed-items") else "Unlisted items have unknown coverage.", "",
            "| Source | Role | Item |", "| --- | --- | --- |", *rows, ""]


def topic_coverage(plans, members, *, snapshot=None):
    snapshot = snapshot or CourseEvidence(plans)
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
        for row in snapshot.teaching[plan["id"]]:
            item_links(row.refs)
            page = weekly_section(row.anchor)
            destination = f"../plans/plan/{plan['id']}/{page}#{row.anchor}"
            link = f"[{row.source}]({destination})"
            if row.operation:
                link += f" · {row.operation}"
            if row.guidance:
                link += f" ({row.guidance})"
            for ref in row.refs:
                evidence.setdefault(ref, {}).setdefault(row.column, []).append(link)
        if not evidence:
            continue
        mapped[week] = evidence, plan
        unassigned.update(evidence.keys() - assigned)
        minutes = snapshot.teaching_minutes(plan)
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
            for week, (evidence, plan) in mapped.items():
                roles = evidence.get(ref, {})
                cells = []
                for column in ("introduce", "practice", "assessment", "assume"):
                    if column in roles:
                        cells.append("<br>".join(roles[column]))
                    elif snapshot.coverage(plan, ref, column) == "gap":
                        cells.append("—" if column == "assume" else "Gap")
                    else:
                        cells.append("Unknown")
                lines.append("| " + " | ".join([item, week, *cells]) + " |")
        lines.append("")
    return "\n".join(lines)


def operation_table(plan):
    lines = [
        "## Operations and tools", "",
        "Each row shows one expected path. Students may take another path. Results describe what to look for.",
        "Tools come from all exact levels referenced by the operation.", "",
        "| Activity | Operations and tools |",
        "| --- | --- |",
    ]
    for step in scheduled(plan):
        links = []
        for op in activity_operations(step):
            tools = ", ".join(catalogue_link(ref, "wiki") for ref in operation_tools(op)) or "No tool claim"
            label = ACTIVITY_ROLES[op["role"]][0]
            ref = operation_ref_for_step(plan, step, op)
            links.append(f"{ref} · {op['action']} {op['result']} ({label} · {tools})")
        detail = "<br>".join(links)
        anchor = heading_anchor(step["id"])
        detail += f' <a id="op-{anchor}"></a>[Activity](activities.md#step-{anchor})'
        lines.append(table_row(step["id"], detail))
    return lines


def table_row(*cells):
    """Keep multiline prompts and support in the cells of one Markdown row."""
    return "| " + " | ".join(" ".join(cell.splitlines()).replace("|", r"\|") for cell in cells) + " |"


def activity_table(steps, exercises, *, lab=False):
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
        if step.get("requires"):
            action += "<br>After " + ", ".join(step["requires"])
        anchor = heading_anchor(step["id"])
        action += f' <a id="step-{anchor}"></a>[Operations](evidence.md#op-{anchor})'
        if lab:
            operations = activity_operations(step)
            roles = dict.fromkeys(ACTIVITY_ROLES[op["role"]][0] for op in operations
                                  if op["role"] != "assume")
            support = " · ".join(roles) or "Support unspecified"
            if operations:
                action += "<br>**Expected observation** · " + operations[-1]["result"]
        else:
            support = step["support"]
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
        if objectives := [*knowledge_objectives(op), *assessed_levels(op)]:
            detail += " · " + " · ".join(objectives)
        lines.append(numbered_text(i, detail))
    return lines


def instructor_checkpoint(exercise):
    lines = checkpoint_lines(exercise)
    for i, question in enumerate(exercise.get("checkpoint", {}).get("checks", []), 1):
        lines.extend(["", f"**Question {i}**", "", *instructor_check(question)])
    return lines


def render_pilot(pilot):
    validate_schedule(pilot)
    return "\n".join([*activity_schedule(pilot), *evidence_tables(pilot)])


def activity_schedule(pilot):
    lines = ["## Activity schedule", ""]
    for kind in ("lecture", "lab"):
        if kind not in pilot:
            continue
        session = pilot[kind]
        label = "Defense" if pilot["key"] == "defense" else kind.title()
        lines.extend([f"### {session_heading(label, session)}", ""])
        if session.get("question"):
            lines.extend([session["question"], ""])
        if kind == "lecture" and session.get("activities"):
            lines.extend(activity_table(session["activities"], pilot["exercises"]))
            continue
        if kind == "lecture" and "activities" in session:
            lines.extend(["No individual lecture activities scheduled.", ""])
        if session.get("focus"):
            lines.extend([session["focus"], ""])
        if session.get("routine"):
            total = sum(m for m, _ in session["tasks"])
            lines.extend([f"The {session['minutes']}-minute lab includes {total} minutes "
                          f"for the {len(session['tasks'])} exercises and {session['routine-minutes']} "
                          "minutes for the shared routine.", ""])
        if not pilot["exercises"] or kind == "lecture":
            lines.extend([f"- {m} min — {task}" for m, task in session.get("tasks", [])])
            lines.append("")
    if "activities" not in pilot and pilot["exercises"]:
        lines.extend(["## Exercise checkpoints", ""])
    activities = pilot.get("activities", [])
    for ref, exercise in pilot["exercises"].items():
        title = exercise["title"]
        minutes = exercise["minutes"]
        steps = [a for a in activities if a["exercise"] == ref]
        lines.extend([f"### {title} · {minutes} minutes", ""])
        if steps:
            lines.extend(activity_table(steps, pilot["exercises"], lab=True))
        else:
            lines.extend(["Draft exercise. Activities have yet to be defined.", ""])
        lines.extend(["**Exercise checkpoint**", ""])
        questions = exercise.get("checkpoint", {}).get("checks", [])
        if not questions:
            lines.extend([*checkpoint_lines(exercise), ""])
        for question in questions:
            check_id = question["id"]
            lines.extend([f"#### {check_id}", "", question["prompt"], "",
                          f"[Assessment evidence](evidence.md#{heading_anchor(check_id)})", ""])
    return lines


def evidence_tables(pilot):
    lines = teaching_links(pilot)
    if "activities" in pilot:
        lines = ["## Curriculum inventory", "", *weekly_outcomes(pilot), *lines]
    if not scheduled(pilot) and not pilot.get("checks"):
        return lines
    lines.extend([
        *operation_table(pilot), "",
        "## Assessment coverage", "",
        "Levels describe what the prompt can reveal. Individual attainment depends on the response and help received.", "",
        "| Check | Prompt | Guidance and limits | Indicator levels |",
        "| --- | --- | --- | --- |",
    ])
    for c in pilot.get("checks", []):
        limits = " · ".join(filter(None, [c.get("guidance"), c.get("limitations")]))
        anchor = heading_anchor(c["id"])
        prompt = f'<a id="{anchor}"></a>[Checkpoint](activities.md#{anchor})'
        cells = [f"{check_format(c)} · {c['id']}", prompt,
                 limits, check_levels(c)]
        lines.append(table_row(*cells))
    return lines


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if the view is stale")
    args = parser.parse_args()
    for view, result in format_pages(views(load_plans())).items():
        if args.check:
            if not view.exists() or view.read_text() != result:
                parser.error(f"Stale {view}. Regenerate with uv run python design/helpers/render/render_scope.py")
        else:
            view.parent.mkdir(parents=True, exist_ok=True)
            view.write_text(result)
