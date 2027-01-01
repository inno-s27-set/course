"""Review individual evidence using only publishable assessment metadata."""
if not __package__:
    import _bootstrap

import argparse
from collections import defaultdict

from competency_model import load_competencies
from course_evidence import CourseEvidence
from format_views import format_page
from plans import CURRICULUM, check_format, generated_notice, scheduled_checks, target_parts
from render.progression import KNOWLEDGE, alignment, knowledge_findings, term_link
from render.progression_view import decision_label
from render.weekly_intent import keys, label, targets

OUTPUT = CURRICULUM.parent / "views/assessment.md"
INTRO = """# What can each assessment establish about individual work?

Start with the [exam pilot](#individual-exam) or find a scheduled question by week.
Review [objectives without checks](#objectives-without-checks) before inferring what everyone can do.
These plans leave [grading and eligibility](../assessment/assessment.md#evidence-for-each-component) unchanged.

- **Quiz** · Individual reasoning about supplied evidence on the assigned variant. The source week and competency identify eligible material. Only assessed operations establish a target. A selected answer cannot establish independent tool use.
- **Optional practice** · Anyone can rehearse a checkpoint. Its presence gives no evidence that every student attempted it.
- **Sample** · A TA chooses a question at a completed checkpoint. Each student must participate in [one individual checkpoint defense per period](../assessment/assessment.md#frequency), in Weeks 2–5 and 6–9. [Guided completion counts](../assessment/assessment.md#formative-checkpoint-defenses) and earns no points. Only the selected action is observed.
- **Lab result** · Automatic checks test behavior and report completeness. Students may use the full repair sequence. A shared result or coverage across a group cannot identify each student's decisions.

Read **guided** as help with the decision and **independent** as leaving the decision to the student. Actual assistance needs a separate record.
Compare exact earlier practice with the [preparation review](preparation.md), which also considers decision, performance and supplied help.
A missing direct match leaves preparation open. A prerequisite earns no assessment credit.
[Progression](progression.md) compares checks with knowledge actions and proposed indicator minimums. A higher level cannot replace an exact match.
Take unresolved judgments to the [individual evidence review](../competencies/evidence-review.md).

## Individual exam

The [pilot minimums](../assessment/grading.md#proposed-minimums) require individual evidence of investigation, evaluation and independence.
See the [required and partial competencies](../assessment/competency-evidence.md#required). Each student works on one incident. A rotating sample across the group cannot establish every boundary or tool for everyone.
Weekly targets below describe intent. The exam has no complete mapping to exact operation checks.

- [Week 10 investigation](../assessment/exam.md#lab-10) · Submit the report and applied repair under supervision. The incident, requirements, diffs, candidate repairs and an incomplete check are supplied. Students select evidence, distinguish repairs and test a violation themselves.
- [Week 11 defense](../assessment/exam.md#individual-defense) · Replay evidence from the frozen submission, predict both repairs on a changed case and independently choose and interpret a check. Students who submit early may volunteer in Week 10. Only those who pass early are excused from Week 11.
"""


def classification(check, data):
    if check["id"].startswith("CHECK@QUIZ-"):
        return f"Individual · eligible material from Week {check['week']} · {check['competency']}"
    for group in [data["pilot"], *data["checks"].values()]:
        if check["id"] in group:
            status, kind = group[check["id"]]
            return status + " · " + {"Practice": "Optional practice", "Sample": "Sample · individual if selected",
                                     "Result": "Result · method unobserved",
                                     "Completeness": "Completeness · method unobserved"}.get(kind, kind)
    return "Participation unknown"


def comparison(course, event, action):
    if event.item.startswith(KNOWLEDGE):
        entry = course.knowledge["by-id"].get(event.item, {})
        expected = entry.get("expectation")
        if action == "?":
            return "Action unresolved"
        if expected == "excluded" or isinstance(expected, list) and action not in expected:
            return "Check beyond expectation · " + decision_label(entry)
        return decision_label(entry)
    if event.item.startswith("LVL@"):
        owner, path = target_parts(event.item)
        indicator = course.records[owner]["indicators"][path.split("/")[0]]
        findings = alignment(indicator, [event])
        return next((f for f in findings if f.startswith("Check beyond minimum")),
                    "Proposed minimum · " + indicator["expectations"]["minimum"])
    return "Level unresolved"


def practice(events, key):
    matches = dict.fromkeys((e.week, e.guidance) for e in events
                            if e.role == "practise" and key[1] != "?" and key in keys(e))
    if not matches:
        return "No earlier exact practice mapped"
    return "Earlier practice " + ", ".join(
        f"[W{week}](../plans/plan/PLAN-{week:02}/evidence.md) {guidance}" for week, guidance in matches)


def missing_checks(course):
    by_indicator = defaultdict(list)
    for event in course.scheduled.events:
        if event.item.startswith("LVL@"):
            by_indicator[event.item.rsplit("/", 1)[0]].append(event)
    for ref, entry in course.knowledge["by-id"].items():
        for finding in knowledge_findings(entry.get("expectation", "pending"), entry):
            if finding.startswith("No ") and finding.endswith(" check mapped"):
                yield f"- {term_link(ref)} · {finding}"
    for owner, record in course.records.items():
        for key, indicator in record["indicators"].items():
            ref = f"LVL@{owner}//{key}"
            for finding in alignment(indicator, by_indicator[ref]):
                if finding.startswith("No independent"):
                    yield f"- {indicator['action']} · `{ref}` · {finding}"


def render(course, data):
    direct = defaultdict(list)
    for demand in course.preparation.demands:
        root = demand.path[0]
        if len(demand.path) == 1 and "check" in root.at and not root.item.startswith("TOOL@"):
            direct[root.at["check"]].append(demand)

    lines = [generated_notice("render_assessment.py", "design/plans/plan/PLAN-*/plan.ncl",
                              "design/curriculum/competencies.ncl", "design/curriculum/knowledge.ncl",
                              "design/competencies/cmp/*.ncl"), "", INTRO]
    for key in ("workshop", "defense"):
        if key not in course.plans:
            continue
        plan = course.plans[key]
        lines.extend([f"[Week {plan['week']} evidence](../plans/plan/{plan['id']}/evidence.md)", ""])
        earlier = [e for e in course.scheduled.events if e.week < plan["week"]]
        intended = targets(plan.get("outcomes", {}).get("expected", {}))
        lines.extend([f"- {label(item)} · {practice(earlier, item)}" for item in intended]
                     or ["No exact performance specified in the weekly outcomes."])
        lines.append("")

    for plan in sorted(course.plans.values(), key=lambda p: p["week"]):
        week = plan["week"]
        lines.extend([f"## Week {week}", "",
                      f"[Weekly evidence](../plans/plan/{plan['id']}/evidence.md) · "
                      f"[Preparation paths](preparation.md#week-{week})", ""])
        checks = scheduled_checks(plan)
        if not checks:
            lines.extend(["No quiz or checkpoint mapped. Other assessment coverage remains open.", ""])
        for check in checks:
            ident = check["id"]
            lines.extend([f"### {ident}", "", f"{check_format(check)} · {classification(check, data)} · "
                          f"guidance {check.get('guidance', 'unknown')}", ""])
            if any("review-gap" in op for op in check["operations"]):
                lines.extend(["At least one operation needs target review.", ""])
            if not any(d.path[0].role == "check" for d in direct[ident]):
                lines.extend(["No exact assessment target mapped.", ""])
            for demand in direct[ident]:
                event = demand.path[0]
                assessed = event.role == "check"
                for item in keys(event):
                    fields = ["Checks" if assessed else "Requires", label(item)]
                    if assessed:
                        fields.append(comparison(course, event, item[1]))
                    if event.occurrences:
                        fields.append(f"{len(event.occurrences)} operations for this target")
                    fields.extend([practice(demand.earlier, item), f"Preparation {demand.preparation}"])
                    lines.append("- " + " · ".join(fields))
            lines.append("")
    lines.extend(["## Objectives without checks", "",
                  "These [knowledge actions](../curriculum/knowledge.md) lack a direct scheduled check or the "
                  "[proposed minimum](../curriculum/expectations.md) lacks an independent check at that level. "
                  "Incomplete plans and unmapped exam criteria limit this comparison.", "",
                  *(list(missing_checks(course)) or ["No missing checks identified."])])
    return "\n".join(lines).rstrip() + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if the review is stale")
    args = parser.parse_args(argv)
    result = format_page(OUTPUT, render(CourseEvidence.load(), load_competencies()))
    if args.check:
        if not OUTPUT.exists() or OUTPUT.read_text() != result:
            parser.error(f"Stale {OUTPUT}. Run render_assessment.py")
    else:
        OUTPUT.write_text(result)


if __name__ == "__main__":
    main()
