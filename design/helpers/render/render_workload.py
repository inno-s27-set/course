"""Reconcile student time and one TA's capacity without adding nested budgets."""
if not __package__:
    import _bootstrap

import argparse

from format_views import format_pages
from plans import CURRICULUM, ROUTINE, export_nickel, generated_notice, load_plans
from simulate_workload import STUDY, requests, schedule, simulate

OUTPUT = CURRICULUM.parent / "views/workload.md"

STUDENT_OUTPUT = CURRICULUM.parents[1] / "students/views/workload.md"

# Numeric assumptions from course-workload, the scope proposal and the exam pilot.
# Tests check the figures against the published sources.
COURSE = 108 * 45
LECTURE, LAB = 90, 180
CATCH_UP, REVISION = 120, 30
GROUP, LIVE, TRANSITION = 25, 5, 1


def balance(limit, used):
    if used > limit:
        return f"{used - limit} over"
    if used < limit:
        return f"{limit - used} unallocated"
    return "fits"


def student_row(week, plan):
    lecture, lab = plan.get("lecture", {}), plan.get("lab", {})
    lecture_time = lecture.get("minutes") if week <= 10 else 0
    lab_time = lab.get("minutes")
    tasks = [minutes for minutes, _ in lab.get("tasks", [])]
    routine = lab.get("routine-minutes", 0)
    # The workshop quiz is its first exercise. Earlier quizzes are inside the routine.
    quiz = ROUTINE[0][0] if lab.get("routine") else tasks[0] if week == 10 and tasks else 0
    label = f"[{week}](../plans/plan/{plan['id']}/activities.md)" if plan else str(week)
    detail = []
    if week <= 10:
        detail.append("lecture " + balance(LECTURE, lecture_time) if lecture_time is not None else "lecture unknown")
    if lab_time is None:
        detail.append("lab unknown")
    else:
        detail.append("lab " + balance(LAB, lab_time))
        if tasks:
            detail.append("allocation " + balance(lab_time, sum(tasks) + routine))
        else:
            detail.append("allocation unknown")
    if week == 11:
        work = " + ".join(map(str, tasks)) + " (slots and buffer)" if tasks else "unknown"
    elif tasks:
        work = " + ".join(map(str, tasks[1:] if week == 10 else tasks))
    else:
        work = "unknown"
    timed = plan.get("activities", [])
    if tasks:
        work += f" = {sum(tasks) - (quiz if week == 10 else 0)}"
    if timed:
        minutes = sum(a["minutes"] for a in timed)
        work += f" ({minutes} detailed)"
        if tasks and minutes > sum(tasks):
            detail.append(f"activities {minutes - sum(tasks)} over")
    detail = [entry for entry in detail if not entry.endswith(" fits")] or ["Fits"]
    cells = [label, lecture_time, lab_time, routine if lab else None, quiz if lab else None,
             work, CATCH_UP if week <= 10 else 0, REVISION if 2 <= week <= 10 else 0, ", ".join(detail)]
    return "| " + " | ".join("unknown" if v is None else str(v) for v in cells) + " |"


def scenarios(plans, config):
    for week, plan in sorted(plans.items()):
        if not plan.get("lab", {}).get("routine"):
            continue
        try:
            events = schedule(plan, config["briefing"], config["closing"])
        except ValueError as error:
            yield f"| {week} | Unavailable · {error} | — | — | — |"
            continue
        for name, scenario in config["scenarios"].items():
            jobs = simulate(requests(events, config["common"], scenario),
                            start=events["support"], stop=events["stop"],
                            help_minutes=config["help-minutes"], check_minutes=config["check-minutes"],
                            leave_minutes=config["leave-minutes"])
            due = [j for j in jobs if j.kind == "due"]
            used = sum(j.duration for j in jobs if j.start is not None)
            yield (f"| {week} | {name} | {sum(j.duration for j in jobs)} | {used} | "
                   f"{sum(j.start is not None for j in due)}/{len(due)} |")


def defense(lab, *, live=LIVE):
    if not lab.get("tasks") or "minutes" not in lab:
        return "Week 11 capacity is unknown until the defense slots and session length are scheduled."
    slots = lab["tasks"][0][0]
    needed = GROUP * (live + TRANSITION)
    margin = lab["minutes"] - needed
    result = f"{margin} minutes remain for delays" if margin >= 0 else f"the session runs {-margin} minutes over"
    return (f"Allow {live} minutes live and {TRANSITION} minute for scoring and transition per student. "
            f"{GROUP} slots need {needed} minutes, including {GROUP * TRANSITION} for scoring and transitions. "
            f"Slot allocation of {slots} minutes · {balance(slots, needed)}. "
            f"With {lab['minutes']} minutes available, {result}.")


def course_budget():
    scheduled = 10 * LECTURE + 11 * LAB
    independent = COURSE - scheduled
    reserve = independent - 10 * CATCH_UP - 9 * REVISION
    return scheduled, independent, reserve


def render_student(plans):
    weeks = {p["week"]: p for p in plans.values()}
    scheduled, independent, reserve = course_budget()
    routine = ", ".join(f"{minutes} for {name}" for minutes, name in ROUTINE)
    sections = [
        generated_notice("render_workload.py", "design/plans/plan/PLAN-*/plan.ncl"),
        "# How much time should I allow?",
        f"The [semester roadmap](../schedule.md) reserves {scheduled / 60:g} hours in class and "
        f"{independent / 60:g} hours for independent work. Of those independent hours, "
        f"{reserve / 60:g} remain unallocated. Use Moodle for official dates and deadlines.",
        "## Minutes by week",
        "The lab block already includes the shared routine and exercises. "
        f"The routine allows {routine}. The [quiz](../quizzes.md) has a **{ROUTINE[0][0]}-minute limit**. "
        "In Week 10 it opens the investigation session instead. "
        "Unknown means the plan has no estimate yet.",
        f"Include any [before-class setup](../setup.md#before-class) in Week 1’s {CATCH_UP} minutes. "
        "Use the revision allowance before each quiz, including any earlier material.",
    ]
    rows = ["| Week | Lecture | Lab block | Routine inside lab | Setup and catch-up | Quiz revision |",
            "| --- | ---: | ---: | ---: | ---: | --- |"]
    exercises = ["## Pacing inside the lab",
                 "Use these estimates to pace yourself. Check the lab instructions for deadlines."]
    for week in range(1, 12):
        plan = weeks.get(week, {})
        lab = plan.get("lab", {})
        lecture = plan.get("lecture", {}).get("minutes", "unknown") if week <= 10 else "—"
        routine_time = lab.get("routine-minutes", 0) if lab else "unknown"
        revision = f"[{REVISION} for Week {week - 1}](../revision.md#week-{week - 1})" if 2 <= week <= 10 else "—"
        rows.append(f"| [Week {week}](weeks.md#week-{week}) | {lecture} | {lab.get('minutes', 'unknown')} "
                    f"| {routine_time} | {CATCH_UP if week <= 10 else '—'} | {revision} |")
        exercises.append(f"### Week {week}")
        tasks = lab.get("tasks", [])
        if week == 11:
            exercises.append("The block covers the whole group. Check Moodle for your own slot and "
                             "[when to attend](../exam.md#when-to-attend-the-defense). "
                             "The length of your individual slot is still unconfirmed.")
            continue
        if week == 10:
            if tasks and "minutes" in lab:
                exercises.append(f"After the {tasks[0][0]}-minute quiz, you have **{lab['minutes'] - tasks[0][0]} "
                                 "minutes** for the [investigation](../exam.md#session-10-investigation), "
                                 "including setup and submission. [Submit before leaving](../exam.md#submit-and-freeze-your-work).")
            tasks = tasks[1:]
        exercises.append("\n".join(f"- **{title}** — {minutes} minutes" for minutes, title in tasks)
                         or "Exercise estimates unknown.")
    return "\n\n".join([*sections, "\n".join(rows), *exercises,
                         "[Semester roadmap](../schedule.md) · [Student guides](README.md)"]) + "\n"


def render(plans, config):
    weeks = {p["week"]: p for p in plans.values()}
    scheduled, independent, reserve = course_budget()
    known = sum(plan.get(kind, {}).get("minutes", 0) for plan in weeks.values() for kind in ("lecture", "lab"))
    reconciliation = "The budgets match." if scheduled == known else f"Session minutes · {balance(scheduled, known)}."
    routine = ", ".join(f"{minutes} for {name}" for minutes, name in ROUTINE)
    notice = generated_notice("render_workload.py", "design/plans/plan/PLAN-*/plan.ncl",
                              "design/studies/ta-workload/scenarios.ncl")
    return f"""{notice}

# Can the course fit its time budget?

The [course constraint](../constraints/con/course-workload.md) gives {COURSE / 60:g} clock hours.
Ten lectures and eleven labs reserve {scheduled / 60:g} hours, leaving {independent / 60:g} for independent work.
Session budgets recorded so far total {known / 60:g} hours against that reservation. {reconciliation}
Missing sessions remain reserved. Check individual weeks for overruns even when the totals agree.

## Student minutes by week

Open a week to inspect the estimates. The lab includes the routine and exercises.
The shared routine includes {routine}.
The quiz column shows time already inside the routine or the first Week 10 task.
Week 10 work excludes that quiz and includes submission in class.
Week 11 reserves the group session for [defenses](#defense-capacity). Each eligible student has one slot.
Detailed activity minutes sit inside the exercise estimates. Without detail only the task budgets are available.
The last column flags deviations from session lengths and lab allocations. A fit covers the budget only.

| Week | Lecture | Lab | Routine | Quiz | Exercises or defense | Setup and catch-up | Revision | Budget check |
| --- | ---: | ---: | ---: | ---: | --- | ---: | ---: | --- |
{chr(10).join(student_row(w, weeks.get(w, {})) for w in range(1, 12))}

The [independent allowance](../delivery/rehearsal.md#timing-assumptions) reserves {10 * CATCH_UP / 60:g} hours for setup and catch-up, including [optional Lab 1 preparation](../plans/plan/PLAN-01/setup.md) in Week 1.
Splitting the revision budget equally gives {REVISION} minutes before each of nine quizzes ({9 * REVISION / 60:g} hours).
That leaves {reserve / 60:g} unallocated hours across the course.
No observed student durations are available here. Time [setup and verification](../delivery/rehearsal.md#practice-budget) with first-year students before relying on the estimates.

## Staff minutes per group

One TA covers [one group of {GROUP}](../constraints/con/group-staffing.md).
Staff setup, fixture preparation, quiz entry and [marking frozen work](../assessment/grading.md#pilot-before-setting-policy) need separate measurements. Their durations are unavailable.
[Checkpoint defenses](../assessment/assessment.md#frequency) run alongside student work. Six or seven two-minute visits would take 12–14 minutes before transitions and follow-up.
The [workload study](../studies/ta-workload/README.md) instead models {config['check-minutes']}-minute checks with help requests, optional checks and departure reviews.
Its [hypothetical arrivals](../studies/ta-workload/scenarios.ncl) leave {config['briefing']} minutes for briefing after the quiz and {config['closing']} for closing.
Compare required visits served with requests. Clustering can leave requests unanswered even when total minutes appear sufficient.

| Week | Scenario | Visit minutes requested | Visit minutes served | Required checks served |
| --- | --- | ---: | ---: | ---: |
{chr(10).join(scenarios(weeks, config))}

## Defense capacity

Plan for [the full group](../constraints/con/defense-capacity.md) even if some students pass early.
Use the [pilot slot](../assessment/competency-evidence.md#what-the-exam-can-establish) and the [Week 11 schedule](../plans/plan/PLAN-11/activities.md).
{defense(weeks.get(11, {}).get('lab', {}))}
A TA covering two groups needs separate sessions. The [timetable](../constraints/con/exam-timetable.md) still needs confirmation.
"""


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if the review is stale")
    args = parser.parse_args(argv)
    plans = load_plans()
    pages = {OUTPUT: render(plans, export_nickel(STUDY / "scenarios.ncl")),
             STUDENT_OUTPUT: render_student(plans)}
    for path, result in format_pages(pages).items():
        if args.check:
            if not path.exists() or path.read_text() != result:
                parser.error(f"Stale {path}. Run render_workload.py")
        else:
            path.write_text(result)


if __name__ == "__main__":
    main()
