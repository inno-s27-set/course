"""Group direct scheduled evidence by the decision an instructor is reviewing."""
from collections import Counter, defaultdict

from plans import check_targets, competency_page, course_terms, generated_notice, scheduled_checks, wiki_term
from render.progression import (KNOWLEDGE, ROLES, alignment, knowledge_findings, source_link, term_link)
from render.render_competency_records import expectations, ordered_indicators


def decision_label(entry):
    expected = entry.get("expectation", "omitted")
    if isinstance(expected, str):
        return expected.capitalize()
    status = "Proposed" if entry.get("proposed") else "Agreed"
    return f"{status} · {', '.join(expected)}"


def timeline(events, detailed):
    """Keep repeated operations, including several operations in the same check."""
    for event in events:
        if event.item.startswith("LVL@"):
            performance = event.item.rsplit("/", 1)[1]
        elif event.item.startswith(KNOWLEDGE) and event.role == "introduce":
            performance = "exposure"
        else:
            performance = ", ".join(event.actions) or "unknown"
        fields = [ROLES[event.role], performance]
        if event.role in ("practise", "check"):
            fields.append(event.guidance)
        elif event.at.get("actor") == "staff":
            fields.append("staff demonstration")
        fields.append(source_link(event, detailed))
        yield "- " + " · ".join(fields)


def progression_view(evidence):
    course = evidence.scheduled
    detailed = {p["id"] for p in course.plans.values() if "activities" in p}
    grouped = defaultdict(list)
    counts = Counter()
    for event in course.events:
        if event.item.startswith((*KNOWLEDGE, "CMP:", "LVL@")):
            key = event.item.rsplit("/", 1)[0] if event.item.startswith("LVL@") else event.item
            grouped[key].append(event)
            counts[event.week, event.role] += 1

    lines = [generated_notice("render_scope.py", "design/curriculum/knowledge.ncl",
                              "design/competencies/cmp/*.ncl", "design/plans/plan/PLAN-*/plan.ncl"),
             "", "# Where do students practise and demonstrate each target?", "",
             "Compare [knowledge actions](#knowledge) and [indicator levels](#indicators) with direct evidence.",
             "Each list starts at the first mapped week and retains later operations, including repeated targets in one check.",
             "Within a week, display order alone cannot establish precedence. Open a source for the supplied help.",
             "See [unresolved mappings](#unresolved-mappings) for checks and competencies without exact levels.", "",
             "Missing practice or checks mean no direct match in the current plans. Incomplete weeks may hide opportunities.",
             "Use the [preparation review](preparation.md) to investigate earlier opportunities and verified gaps.",
             "Planned checks establish neither attainment nor a change to [grading](../assessment/grading.md).",
             "Review individual evidence and proficiency thresholds in [TASK-221](../../backlog/tasks/task-221%20-%20Map-SET-proficiency-expectations-to-practice-and-individual-assessment-evidence.md).",
             "", "## Direct occurrences by week", "",
             "Each operation can contribute several targets. Counts describe mappings. A single assessment may contribute several checks.",
             "A zero leaves coverage unknown outside the reviewed scope.", "",
             "| Weekly evidence | Requires | Introduces | Practises | Checks |", "| --- | ---: | ---: | ---: | ---: |"]
    for plan in sorted(course.plans.values(), key=lambda p: p["week"]):
        week = plan["week"]
        totals = " | ".join(str(counts[week, role]) for role in ROLES)
        lines.append(f"| [Week {week}](../plans/plan/{plan['id']}/evidence.md) | {totals} |")

    lines.extend(["", "## Knowledge", "",
             "Read each [intended action](../curriculum/knowledge.md) separately. Exposure and requirements earn no practice credit.",
             "Proposed actions await agreement. Pending marks an open decision. Omitted means no decision was recorded.",
             "Excluded items have no intended actions. A check beyond expectation asks for an additional action.", ""])

    def section(title, decision, findings, events):
        lines.extend([f"### {title}", "", decision, ""])
        if findings:
            lines.extend(["**Review** · " + " · ".join(findings), ""])
        lines.extend(list(timeline(events, detailed)) or ["No direct occurrence mapped."])
        lines.append("")

    terms = (ref for ref in course_terms() if ref.startswith(KNOWLEDGE))
    for ref in sorted(terms, key=lambda ref: (wiki_term(ref)["title"].casefold(), ref)):
        entry = evidence.knowledge["by-id"].get(ref)
        findings = list(knowledge_findings(entry.get("expectation", "pending"), entry)) if entry else []
        section(term_link(ref), decision_label(entry or {}), findings, grouped[ref])

    lines.extend(["## Indicators", "",
                  "Compare practice with the proposed target and independent checks with the proposed minimum.",
                  "Higher levels cannot replace an exact match. [Entry, minimum and target](../curriculum/expectations.md) remain proposals.", ""])
    for owner, record in evidence.records.items():
        for key, indicator in ordered_indicators(record):
            events = grouped[f"LVL@{owner}//{key}"]
            title = f"[{indicator['action']}](../competencies/cmp/{competency_page(owner)})"
            entry, minimum, target = expectations(indicator)
            decision = f"Entry · {entry} / Minimum · {minimum} / Target · {target}"
            section(title, decision, alignment(indicator, events), events)

    lines.extend(["## Unresolved mappings", "",
                  "A broad competency gives no indicator level. A check may assess knowledge alone or still need review.", ""])
    unresolved = []
    for key, events in grouped.items():
        if key.startswith("CMP:"):
            unresolved.extend([f"**{key}**", "", *timeline(events, detailed), ""])
    for plan in course.plans.values():
        for check in scheduled_checks(plan):
            if check_targets(check)[1] is None:
                unresolved.append(f"- [Week {plan['week']} · {check['id']}](../plans/plan/{plan['id']}/evidence.md) · Assessment levels unknown")
    lines.extend(unresolved or ["No unresolved levels recorded."])
    return "\n".join(lines).rstrip() + "\n"
