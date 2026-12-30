"""Compare authored weekly decisions with the ordered evidence in teaching plans."""
from collections import defaultdict

from course_coverage import Event, analyze, check_rollups, compare, weekly_events
from plans import assessed_levels, CURRICULUM, export_nickel, qualify_activity, scheduled, scheduled_checks
from render.progression import KNOWLEDGE, cell

CATEGORIES = {"knowledge": "knowledge", "levels": "competencies", "tools": "tools"}
ROLES = {"introduce": "Introduction", "demonstrate": "Demonstration",
         "practise": "Practice", "check": "Check", "assume": "Requirement",
         "mention": "Incidental use"}


def teaching_course(plans):
    def teaching(plan):
        # External project and exam expectations are not weekly teaching.
        return (e for e in weekly_events(plan) if e.at["location"] not in ("software-project", "exam"))

    return analyze(plans, export_nickel(CURRICULUM / "prerequisites.ncl")["intrinsic"],
                   event_source=teaching)


def targets(group):
    for action, items in group.get("knowledge", {}).items():
        for item in items:
            yield item, action
    for field in ("levels", "tools"):
        for item in group.get(field, []):
            yield item, ""


def keys(event, *, intrinsic=False):
    actions = event.actions
    if event.item.startswith(KNOWLEDGE) and not actions:
        # An intrinsic prerequisite can explicitly demand a performance. Quiz
        # sampling and broad teaching links cannot fill in a missing action.
        if intrinsic and event.performance in ("recognize", "explain", "apply"):
            actions = (event.performance,)
        elif event.role not in ("introduce", "demonstrate"):
            actions = ("?",)
    for action in actions or ("",):
        yield event.item, action


def label(key):
    item, action = key
    suffix = " · action unknown" if action == "?" else f" · {action}" if action else ""
    if item.startswith("CMP:"):
        suffix += " · level unknown"
    return f"`{cell(item)}`{suffix}"


def decisions(group):
    omitted = [name for field, name in CATEGORIES.items() if field not in group]
    empty = [name for field, name in CATEGORIES.items() if field in group and not group[field]]
    if group.get("scope"):
        yield group["scope"]
    if omitted:
        yield "Undecided — " + ", ".join(omitted) + "."
    if empty:
        yield "None selected — " + ", ".join(empty) + "."


def citation(source):
    path = source.split(" · ")[0]
    if path.startswith(("design/", "labs/", "lectures/", "assessment/", "wiki/")):
        return f"[{source}](../../../../{path})"
    return source


def material(event, plans):
    at = event.at
    plan = plans[at["plan"]]
    location = at["location"]
    exercise = at.get("exercise")
    if "check" in at:
        check = next(c for c in scheduled_checks(plan) if c["id"] == at["check"])
        if "checkpoint" in check:
            exercise = check["checkpoint"].split("//")[-1]
            location = "lab checkpoint"
    path = f"design/plans/plan/{plan['id']}/plan.ncl"
    if location == "quiz":
        path = f"assessment/quizzes/quiz/QUIZ-{event.week:02}.ncl"
    elif exercise:
        path = f"labs/lab-{event.week:02}/lab/exercises/exercise-{exercise[3:]}/exercise.ncl"
    elif location == "lecture":
        path = f"lectures/lecture-{event.week:02}/session.ncl"
    citation = event.source.split(" · ")[0]
    if citation.startswith(("design/", "labs/", "lectures/", "assessment/", "wiki/")):
        path = citation
    source = at.get("operation") or at.get("check") or at["anchor"]
    context = [at.get("timing"), event.evidence, at.get("level")]
    if event.role in ("practise", "check") or event.guidance != "unknown":
        context.append(event.guidance if event.guidance != "unknown" else "guidance unknown")
    if event.performance != "unknown":
        context.append(event.performance)
    if event.changed_case is not None:
        context.append("changed case" if event.changed_case else "same case")
    support = event.support
    if not support and "activity" in at and event.evidence == "planned" and event.role != "mention":
        step = next((s for s in scheduled(plan) if qualify_activity(plan, s) == at["anchor"]), {})
        support = step.get("support")
    if location != "quiz":
        context.extend([event.scope_id, event.scope, support])
    return (f"[W{event.week} {location} · {cell(source)}](../../../../{path}) · "
            + " · ".join(cell(s) for s in context if s))


def source_lines(events, plans):
    # Group only after selecting the action, so each link points to a step
    # that actually elicits it.
    for event in check_rollups(events):
        links = (material(use, plans) for use in event.occurrences or [event])
        yield f"{ROLES[event.role]} · " + "<br>".join(dict.fromkeys(links))


def preparation(need, key, earlier, uncertain, assumed, cycle):
    """Checks are history only. A matching opportunity still needs a scope review."""
    item, action = key
    if cycle or need.unresolved or action == "?" or item.startswith("CMP:"):
        return "Unknown mapping"
    if need.at["_position"] is None:
        return "Unknown timing"
    if need.scope and not need.scope_id:
        return "Unknown decision scope"

    def candidate(e):
        return (e.role != "check" and (not need.scope_id or e.scope_id == need.scope_id)
                and (need.role != "check" or e.role == "practise"))

    matches = [e for e in earlier if candidate(e)]
    if need.changed_case:
        if not any(e.changed_case for e in matches) and any(e.changed_case is None for e in matches):
            return "Unknown case transfer"
        matches = [e for e in matches if e.changed_case]
    if need.guidance == "independent":
        matches = [e for e in matches if e.guidance == "independent"]
    if matches:
        if need.guidance == "unknown" and need.role in ("check", "practise"):
            return "Unknown guidance"
        return "Earlier in week" if any(e.week == need.week for e in matches) else "Prior weeks"
    if key in assumed:
        return "Assumed · verify scope and guidance"
    if any(candidate(e) for e in uncertain):
        return "Unknown order"
    if need.guidance == "independent" and any(candidate(e) and e.guidance == "unknown" for e in earlier):
        return "Unknown guidance"
    if need.guidance == "independent" and any(candidate(e) for e in earlier):
        return "Unsupported independent work"
    if need.guidance == "unknown" and need.role in ("check", "practise"):
        return "Unknown guidance"
    return "Unsupported in mappings"


def weekly_review(plan, course):
    plans = {p["id"]: p for p in course.plans.values()}
    week = plan["week"]
    assumed = plan.get("inputs", {}).get("assumed", {})
    expected = plan.get("outcomes", {}).get("expected", {})
    history = defaultdict(list)
    by_target = defaultdict(list)
    for e in course.events:
        if e.week > week or e.role == "assume":
            continue
        for key in keys(e):
            if e.week == week:
                by_target[key].append(e)
            if e.role != "mention" and not e.unresolved:
                history[key].append(e)

    def sources(events):
        return "<br>".join(dict.fromkeys(source_lines(events, plans))) or "None mapped"

    lines = ["## Weekly intent and evidence", "",
             "Compare the [plan](plan.ncl) with mapped opportunities. Only exact actions and levels match. "
             "Assumptions and checks establish no individual attainment. Missing checks invite review only.", "",
             "### Assumed on entry", "", *decisions(assumed), ""]
    for key in targets(assumed):
        lines.append(f"- {label(key)} · Earlier weeks — {sources(e for e in history[key] if e.week < week)}")
    for row in assumed.get("background", []):
        item = row["item"]
        name = item["unresolved"] if isinstance(item, dict) else item
        prior = sources(e for (ref, _), events in history.items() if ref == name
                        for e in events if e.week < week)
        lines.append(f"- Background · {name} — {row['scope']} ({citation(row['source'])}). Earlier weeks — {prior}")
    lines.extend(["", "### Expected and scheduled outcomes", "", *decisions(expected), "",
                  "Introductions include demonstrations. Incidental tool use earns no practice credit.", ""])
    lines.extend(outcome_rows(plan, plans, expected, by_target))
    lines.extend(preparation_rows(plan, course, history, set(targets(assumed)), sources))
    return [*lines, ""]


def outcome_rows(plan, plans, expected, by_target):
    lines = []
    intended = dict.fromkeys(targets(expected))
    for key in dict.fromkeys([*intended, *by_target]):
        item, action = key
        field = "knowledge" if item.startswith(KNOWLEDGE) else "tools" if item.startswith("TOOL@") else "levels"
        if item.startswith(KNOWLEDGE) and not action:
            status = "Exposure"
        elif key in intended:
            status = "[Expected](plan.ncl)"
        elif all(e.role == "mention" for e in by_target[key]):
            status = "Incidental only"
        elif action == "?" or item.startswith("CMP:") or any(e.unresolved for e in by_target[key]):
            status = "Unknown mapping"
        else:
            status = "Additional" if field in expected else "Undecided"
        events = by_target[key]
        missing = []
        if not any(e.role in ("introduce", "demonstrate") for e in by_target.get((item, ""), [])):
            missing.append("introduction")
        for title, role in (("practice", "practise"), ("check", "check")):
            if not any(e.role == role for e in events):
                missing.append(title)
        gap = " · No mapped " + " or ".join(missing) if missing and key in intended else ""
        lines.append(f"- **{status}** · {label(key)}{gap}")
        lines.extend(f"  - {source}" for source in source_lines(events, plans))

    for check in scheduled_checks(plan):
        if (any("review-gap" in op for op in check["operations"])
                or "sampling" not in check and not any(assessed_levels(op) for op in check["operations"])):
            location = "quiz" if check.get("kind") == "Quiz" else "assessment"
            at = dict(plan=plan["id"], location=location, check=check["id"], anchor=check["id"])
            event = Event("", "check", at, check["id"], guidance=check.get("guidance", "unknown"))
            lines.append(f"- **Unknown indicator level** · {material(event, plans)}")

    return lines or ["No outcomes or teaching mapped."]


def preparation_rows(plan, course, history, accepted, sources):
    week = plan["week"]
    lines = ["", "### Preparation before use", "",
                  "Compare the first use of each demand under the stated guidance. Unordered uses remain separate. "
                  "Checks never supply preparation. Unsupported means no suitable preparation or assumption is mapped. "
                  "Missing evidence leaves [preparation](../../../coverage.md#findings) unknown.", ""]
    groups = defaultdict(list)
    for demand in course.demands:
        need = demand.path[-1]
        if need.week != week:
            continue
        for key in keys(need, intrinsic=len(demand.path) > 1):
            groups[key, need.role, need.guidance, need.evidence, need.scope_id, need.scope,
                   need.performance, need.changed_case, need.support, need.unresolved, demand.cycle].append(demand)
    if not groups:
        lines.append("No requirements mapped.")
    for (key, *_), demands in groups.items():
        for demand in demands:
            root, need = demand.path[0], demand.path[-1]
            if any(compare(other.path[0].at, root.at) == -1 for other in demands):
                continue
            earlier, uncertain = [], []
            for e in history[key]:
                if e.evidence != need.evidence or e is root:
                    continue
                order = compare(e.at, root.at)
                if order == -1:
                    earlier.append(e)
                elif order is None:
                    uncertain.append(e)
            result = preparation(need, key, earlier, uncertain, accepted, demand.cycle)
            incomplete = []
            if result.startswith("Unsupported") and key[1]:
                incomplete = [e for e in history[key[0], "?"] if e.evidence == need.evidence
                              and e.role != "check" and compare(e.at, root.at) in (-1, None)
                              and (need.role != "check" or e.role == "practise")]
                if incomplete:
                    result = "Unknown earlier action"
            uses = [e for e in root.occurrences if len(demand.path) > 1 or key in keys(e)]
            lines.append(f"- **{result}** · {label(key)} — {sources(uses or [root])}")
            for edge in demand.path[1:]:
                lines.append(f"  - [Prerequisite](../../../curriculum/prerequisites.ncl) · {edge.item} · "
                             + " · ".join(filter(None, [edge.performance, edge.scope_id, edge.scope,
                                                       edge.reason, citation(edge.source)])))
            for title, events in (("Earlier weeks", [e for e in earlier if e.week < week]),
                                  ("Earlier this week", [e for e in earlier if e.week == week]),
                                  ("Order unknown", uncertain), ("Action unknown", incomplete)):
                if events:
                    lines.append(f"  - {title} — {sources(events)}")
    return lines
