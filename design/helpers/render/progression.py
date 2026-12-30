"""Render knowledge decisions, weekly learning and alignment with scheduled evidence."""
from collections import defaultdict

from course_coverage import analyze, scheduled_events
from plans import (ACTIVITY_ROLES, KNOWLEDGE_ACTIONS, check_targets, course_terms, operation_learning,
                   HELPERS, competency_page, export_nickel, generated_notice,
                   qualify_activity, scheduled, scheduled_checks, target_parts, wiki_path, wiki_term)
from render.render_competency_records import expectations, ordered_indicators


def level_events(plan):
    """Keep operation roles and checkpoint evidence separate at the exact level."""
    for event in scheduled_events(plan):
        if event.item.startswith("LVL@") and ("operation" in event.at or "check" in event.at):
            yield event


KNOWLEDGE = ("CONCEPT@", "PRIN@")


def cell(text):
    return " ".join(text.splitlines()).replace("|", r"\|")


def term_link(ref, prefix="../"):
    return f"[{cell(wiki_term(ref)['title'])}]({prefix}{wiki_path(ref)})"


def knowledge_page(index):
    """Use wiki membership for the rows so the schedule cannot change the scope."""
    lines = [generated_notice("render_scope.py", "design/curriculum/knowledge.ncl"), "",
             "# SET knowledge expectations", "",
             "Each row links to a course concept or principle in the wiki.",
             "Read the [four actions](../model.md#what-students-should-retain) independently.",
             "A tick marks an intended action. A dash leaves that action unspecified.", "",
             "Proposed targets await review. Adopted targets are agreed.",
             "Pending flags an open question. Omitted means no decision was recorded.",
             "Excluded items serve as background only.", "",
             "Edit [knowledge.ncl](knowledge.ncl). Compare [scheduled practice and checks](progression.md#knowledge)",
             "separately from [proficiency expectations](expectations.md) and [grading rules](../assessment/assessment.md)."]
    for prefix, heading in (("CONCEPT@", "Concepts"), ("PRIN@", "Principles")):
        lines.extend(["", f"## {heading}", "",
                      "| Term | Decision | " + " | ".join(a.title() for a in KNOWLEDGE_ACTIONS) + " |",
                      "| --- | --- | --- | --- | --- | --- |"])
        terms = (ref for ref in course_terms() if ref.startswith(prefix))
        for ref in sorted(terms, key=lambda ref: (wiki_term(ref)["title"].casefold(), ref)):
            decision = index["by-id"].get(ref, {})
            expected = decision.get("expectation", "omitted")
            if isinstance(expected, str):
                status = expected.title()
                actions = ()
            else:
                status = "Proposed" if decision.get("proposed") else "Adopted"
                actions = expected
            marks = ["✓" if action in actions else "—" for action in KNOWLEDGE_ACTIONS]
            lines.append("| " + " | ".join([term_link(ref), status, *marks]) + " |")
    return "\n".join(lines) + "\n"


def weekly_outcomes(plan):
    """Group contextual student actions without promoting requirements or checks to practice."""
    catalogue = export_nickel(HELPERS.parent / "registry.ncl")["competencies"]
    practice = defaultdict(list)
    knowledge = []
    for step in scheduled(plan):
        if step.get("actor") == "staff":
            continue
        for ref, role in step.get("teaching", {}).items():
            if ref.startswith(KNOWLEDGE) and role in ("guided", "independent"):
                knowledge.append(f"| {term_link(ref, '../../../')} | Unknown | {role.capitalize()} | {cell(step['task'])} |")
        for op in step.get("operations", []):
            for ref, role, actions in operation_learning(op):
                if role in ("assume", "introduce"):
                    continue
                if ref.startswith(KNOWLEDGE):
                    knowledge.append(f"| {term_link(ref, '../../../')} | {', '.join(actions) or 'Unknown'} | "
                                     f"{op['role'].capitalize()} | {cell(op['action'])} |")
                if ref.startswith("LVL@"):
                    practice[ref, role].append(op["action"])
    lines = ["## Weekly learning outcomes", "",
             "These actions come from scheduled student practice. The levels describe the task with the available help.",
             "See [course progression](../../../curriculum/progression.md) for introductions, prerequisites and checks.", ""]
    if not practice:
        lines.extend(["No practice mapped to specific indicator levels.", ""])
    else:
        lines.extend(["| Performance | Level | Support | What students practise |", "| --- | --- | --- | --- |"])
    for (ref, role), actions in practice.items():
        owner, path = target_parts(ref)
        indicator, level = path.split("/")
        action = catalogue[owner.removeprefix("CMP:")]["indicators"][indicator]["action"].replace("|", r"\|")
        link = f"[{action}](../../../competencies/cmp/{competency_page(owner)})"
        guidance = ACTIVITY_ROLES[role][2].capitalize()
        detail = cell("<br>".join(dict.fromkeys(actions)))
        lines.append(f"| {link} | {level.capitalize()} | {guidance} | {detail} |")
    if knowledge:
        lines.extend(["", "| Knowledge | Action | Support | What students practise |",
                      "| --- | --- | --- | --- |", *knowledge])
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
    levels = ("basic", "intermediate", "advanced")
    for event in events:
        level = event.item.rsplit("/", 1)[1]
        if event.role == "practise" and target in levels and levels.index(level) > levels.index(target):
            findings.append(f"Additional practice · {level}")
        if event.role == "check" and minimum in levels and levels.index(level) > levels.index(minimum):
            findings.append(f"Check beyond minimum · {level}")
    return list(dict.fromkeys(findings))


def knowledge_findings(expected, entry):
    if expected == "pending":
        yield "Expectation undecided"
    else:
        targets = [] if expected == "excluded" else expected
        for role, label, extra in (("practises", "practice", "Additional practice"),
                                   ("checks", "check", "Check beyond expectation")):
            mapped = {action for use in entry[role] for action in use["actions"]}
            for action in targets:
                if action not in mapped:
                    yield f"No {action} {label} mapped"
            for action in sorted(mapped.difference(targets)):
                yield f"{extra} · {action}"
    if any(use["guidance"] == "unknown" for use in entry["practises"] + entry["checks"]):
        yield "Support unresolved"
    if any(not use["actions"] for field in ("requires", "practises", "checks") for use in entry[field]):
        yield "Action unresolved"


def weekly_section(anchor):
    if anchor in ("", "overview"):
        return "README.md"
    return "activities.md" if anchor == "activity-schedule" else "evidence.md"


def source_link(event, detailed, suffix=""):
    point = event.at
    anchor = ""
    if point["location"] == "quiz":
        anchor = "#overview"
    elif point["plan"] in detailed:
        if "operation" in point and "check" not in point:
            anchor = "#operations-and-tools"
        elif "check" in point:
            anchor = "#assessment-coverage"
        elif "activity" in point:
            anchor = "#activity-schedule"
    source = point.get("operation") or event.source
    return f"[Week {event.week} · {source}{suffix}](../plans/plan/{point['plan']}/{weekly_section(anchor.lstrip('#'))}{anchor})"


def occurrences(course, detailed):
    support = {qualify_activity(p, step): step.get("support", "")
               for p in course.plans.values() for step in scheduled(p)}
    for event in course.events:
        if not event.item.startswith((*KNOWLEDGE, "LVL@", "CMP:")):
            continue
        item = event.item
        performance = "unknown"
        if item.startswith(KNOWLEDGE):
            item = term_link(item)
            performance = "Exposure" if event.role == "introduce" else ", ".join(event.actions) or "unknown"
        elif item.startswith("LVL@"):
            item, performance = item.rsplit("/", 1)
        help_text = [event.guidance]
        if event.at["location"] != "quiz":
            help_text.append(event.support or support.get(event.source))
        if event.changed_case is not None:
            help_text.append("changed case" if event.changed_case else "same case")
        detail = cell(" · ".join(filter(None, help_text)))
        yield (f"| {source_link(event, detailed)} | {item} | {ROLES[event.role]} | "
               f"{performance} | {detail} |")


def preparation_gaps(course, detailed):
    for demand in course.demands:
        event = demand.path[-1]
        if event.role not in ("assume", "check"):
            continue
        if event.item.startswith("LVL@"):
            actions = [None]
        elif event.item.startswith(KNOWLEDGE):
            actions = event.actions
        else:
            continue
        for action in actions:
            def eligible(e):
                return (e.role == "practise" or event.role == "assume") and (
                    action is None or action in e.actions)

            earlier = [e for e in demand.earlier if eligible(e)]
            if earlier:
                if (event.role != "check" or event.guidance != "independent"
                        or any(e.guidance == "independent" for e in earlier)):
                    continue
                reason = "Review reduced support" if all(e.guidance == "guided" for e in earlier) else "Support unresolved"
            elif any(eligible(e) for e in demand.uncertain):
                reason = "Order unresolved"
            elif action and any(e.role == "practise" and not e.actions for e in demand.earlier + demand.uncertain):
                reason = "Earlier action unresolved"
            else:
                reason = "No earlier match mapped"
            detail = f" · {ROLES[event.role]} {event.item}"
            if action:
                detail += f" · {action}"
            sources = [use for use in event.occurrences if action is None or action in use.actions]
            links = ", ".join(source_link(use, detailed, detail) for use in sources or [event])
            yield f"- {reason} · {links}"


def progression(plans, records, knowledge, *, course=None):
    notice = generated_notice("render_scope.py", "design/curriculum/knowledge.ncl",
                              "design/competencies/cmp/*.ncl", "design/plans/plan/PLAN-*/plan.ncl")
    lines = [notice, "", "# Course progression", "",
             "Compare the [proposed course expectations](expectations.md) with scheduled operations and checks.",
             "Each cell shows what students need, encounter, practise or can demonstrate. Support and proficiency are separate.",
             "A check is an opportunity. Even an independent prompt does not guarantee individual evidence or change grading.", "",
             "Only exact actions and levels count. Gaps concern direct mappings in these plans. A dash means no mapping or finding.",
             "See [scheduled occurrences](#scheduled-occurrences) for sources and support and the [preparation report](../coverage.md) for indirect requirements.", "",
             "## Knowledge", "",
             "Compare [SET expectations](knowledge.md) with student practice and checks separately. Pending includes omitted decisions.",
             "Proposed actions are under review. See the [pilot findings](reviews/knowledge-pilot.md) for Weeks 3, 4 and 7.",
             "Unknown actions earn no match. A missing check invites review only. Some targets need no individual assessment.", "",
             "| Concept or principle | Expected | Practice | Checks | Review |", "| --- | --- | --- | --- | --- |"]
    course = course or analyze(plans, event_source=scheduled_events)
    weeks = [p for p in plans.values() if scheduled(p) or scheduled_checks(p)]
    events = defaultdict(list)
    for event in course.events:
        if event.item.startswith("LVL@"):
            events[event.item.rsplit("/", 1)[0]].append(event)
    for item in knowledge["order"]:
        decision = knowledge["by-id"][item]
        expected = decision.get("expectation", "pending")
        label = expected if isinstance(expected, str) else ", ".join(expected)
        if decision.get("proposed"):
            label = "Proposed · " + label
        cells = [term_link(item), label]
        for role in ("practises", "checks"):
            actions = (a for use in decision[role] for a in (use["actions"] or ("unknown",)))
            cells.append(", ".join(dict.fromkeys(actions)) or "—")
        cells.append("<br>".join(knowledge_findings(expected, decision)) or "—")
        lines.append("| " + " | ".join(cells) + " |")
    lines.extend(["", "## Indicator progression", "",
                  "Compare practice with the target and independent checks with the minimum. Higher levels cannot fill missing exact matches.", ""])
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

    detailed = {p["id"] for p in plans.values() if "activities" in p}
    lines.extend(["", "## Scheduled occurrences", "",
                  "Follow the week and source ID to inspect the operation, requirement or prompt. Unknown means the mapping is incomplete.", "",
                  "| Source | Item | Role | Performance | Guidance and support |", "| --- | --- | --- | --- | --- |",
                  *occurrences(course, detailed), "",
                  "## Preparation to review", "",
                  "Look for earlier practice of the exact knowledge action or level. Exposure alone supplies no knowledge action.",
                  "An introduction to an exact level can prepare a requirement. Checks need earlier practice.",
                  "Review entry assumptions, timing and changes in help before drawing conclusions.", ""])
    lines.extend(list(preparation_gaps(course, detailed)) or ["No unmatched requirements or checks at a specified performance."])
    lines.extend(["", "## Unresolved mappings", "",
                  "Checks with only knowledge targets or a review gap provide no exact indicator level.", ""])
    unknown = []
    for plan in weeks:
        for check in scheduled_checks(plan):
            if check_targets(check)[1] is None:
                unknown.append(f"- Week {plan['week']} · {check['id']} · Assessment levels unknown")
    lines.extend(unknown or ["No unresolved operation or check mappings recorded."])
    return "\n".join(lines) + "\n"
