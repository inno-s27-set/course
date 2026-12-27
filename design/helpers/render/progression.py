"""Derive weekly learning and course alignment from scheduled evidence."""
from collections import defaultdict

from course_coverage import analyze, scheduled_events
from plans import ACTIVITY_ROLES, HELPERS, competency_page, export_nickel, generated_notice, scheduled, target_parts
from render.render_competency_records import expectations, ordered_indicators


def level_events(plan):
    """Keep operation roles and checkpoint evidence separate at the exact level."""
    for event in scheduled_events(plan):
        if event.item.startswith("LVL@") and ("operation" in event.at or "check" in event.at):
            yield event


def weekly_outcomes(plan):
    """Group contextual student actions without promoting requirements or checks to practice."""
    catalogue = export_nickel(HELPERS.parent / "registry.ncl")["competencies"]
    practice = defaultdict(list)
    for step in scheduled(plan):
        for op in step["operations"]:
            for ref in op.get("practises", []):
                if ref.startswith("LVL@"):
                    practice[ref, op["role"]].append(op["action"])
    lines = ["## Weekly learning outcomes", "",
             "These actions come from scheduled student practice. The levels describe the task with the available help.",
             "See [course progression](../../../curriculum/progression.md) for introductions, prerequisites and checks.", ""]
    if not practice:
        return [*lines, "No practice mapped to specific indicator levels.", ""]
    lines.extend(["| Performance | Level | Support | What students practise |", "| --- | --- | --- | --- |"])
    for (ref, role), actions in practice.items():
        owner, path = target_parts(ref)
        indicator, level = path.split("/")
        action = catalogue[owner.removeprefix("CMP:")]["indicators"][indicator]["action"].replace("|", r"\|")
        link = f"[{action}](../../../competencies/cmp/{competency_page(owner)})"
        guidance = ACTIVITY_ROLES[role][2].capitalize()
        detail = "<br>".join(dict.fromkeys(actions)).replace("|", r"\|")
        lines.append(f"| {link} | {level.capitalize()} | {guidance} | {detail} |")
    return [*lines, ""]


ROLES = {"assume": "Requires", "introduce": "Introduces", "practise": "Practises", "check": "Checks"}


def alignment(indicator, events):
    """Compare exact levels only. A prompt does not establish individual attainment."""
    findings = []
    expected = indicator["expectations"]
    target, minimum = expected["target"], expected["minimum"]
    if target in indicator["levels"]:
        ref = indicator["levels"][target]["id"]
        if not any(e.role == "practise" and e.item == ref for e in events):
            findings.append(f"No {target} practice mapped")
    if minimum in indicator["levels"]:
        ref = indicator["levels"][minimum]["id"]
        if not any(e.role == "check" and e.item == ref and e.guidance == "independent" for e in events):
            findings.append(f"No independent {minimum} check mapped")
    return findings


def progression(plans, records):
    notice = generated_notice("render_scope.py", "design/competencies/cmp/*.ncl", "design/plans/plan/PLAN-*/plan.ncl")
    lines = [notice, "", "# Indicator progression", "",
             "Compare the [proposed course expectations](expectations.md) with scheduled operations and checks.",
             "Each cell shows what students need, encounter, practise or can demonstrate. Support and proficiency are separate.",
             "A check is an opportunity. Even an independent prompt does not guarantee individual evidence or change grading.", "",
             "Only exact levels count. A dash means no direct mapping. Summary weeks have no detailed evidence here.",
             "Pending expectations remain open. Review gaps with the [preparation report](../coverage.md).", ""]
    course = analyze(plans, {})
    weeks = [p for p in plans.values() if scheduled(p) or p.get("checks")]
    events = defaultdict(list)
    for event in course.events:
        if event.item.startswith("LVL@"):
            events[event.item.rsplit("/", 1)[0]].append(event)
    headers = ["Indicator", "Entry", "Minimum", "Target",
               *(f"[Week {p['week']}](../plans/plan/{p['id']}/README.md)" for p in weeks), "Review"]
    lines.extend(["| " + " | ".join(headers) + " |", "|" + " --- |" * len(headers)])
    for owner, record in records.items():
        for key, indicator in ordered_indicators(record):
            uses = events[f"LVL@{owner}//{key}"]
            action = indicator["action"].replace("|", r"\|")
            cells = [f"[{action}](../competencies/cmp/{competency_page(owner)})", *expectations(indicator)]
            for plan in weeks:
                roles = []
                for event in uses:
                    if event.week == plan["week"]:
                        label = f"{ROLES[event.role]} {event.item.rsplit('/', 1)[1]}"
                        if event.role in ("practise", "check"):
                            label += f" ({event.guidance})"
                        roles.append(label)
                cells.append("<br>".join(dict.fromkeys(roles)) or "—")
            cells.append("<br>".join(alignment(indicator, uses)) or "—")
            lines.append("| " + " | ".join(cells) + " |")

    lines.extend(["", "## Preparation to review", "",
                  "These requirements lack an earlier mapped introduction or practice, or a check lacks earlier practice at the same level.",
                  "Compare entry assumptions and the order of work before changing a plan. Unknown order cannot confirm preparation.", ""])
    gaps = []
    for demand in course.demands:
        event = demand.path[-1]
        if not event.item.startswith("LVL@") or event.role not in ("assume", "check"):
            continue
        earlier = [e for e in demand.earlier if e.role == "practise" or event.role == "assume"]
        if not earlier:
            source = event.at.get("operation") or event.source
            gaps.append(f"- Week {event.week} · {source} · {ROLES[event.role]} {event.item}")
    lines.extend(gaps or ["No unmatched requirements or checks at a specified level."])
    lines.extend(["", "## Unresolved mappings", "",
                  "A competency reference alone leaves the level unknown. Checks explicitly marked as assessing no individual level are excluded.", ""])
    unknown = []
    for e in course.events:
        if e.item.startswith("CMP:") and "operation" in e.at:
            unknown.append(f"- Week {e.week} · {e.at['operation']} · {ROLES[e.role]} {e.item}")
    for plan in weeks:
        for check in plan.get("checks", []):
            if "assesses" not in check:
                unknown.append(f"- Week {plan['week']} · {check['id']} · Assessment levels unknown")
    lines.extend(unknown or ["No unresolved operation or check mappings recorded."])
    return "\n".join(lines) + "\n"
