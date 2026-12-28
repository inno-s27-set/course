"""Course evidence and per-path judgements for both coverage reports."""
from collections import defaultdict
from dataclasses import dataclass, replace

from plans import (
    check_requirements, demonstrates_tool,
    CURRICULUM, operation_tools, scheduled_checks, activity_local, activity_ref, exercise_ends, exercise_ref,
    export_nickel, load_plans, load_registry, knowledge_actions, operation_targets, operation_learning, operation_ref_for_step,
    operation_slug, qualify_activity, wiki_readings,
)


@dataclass
class Event:
    item: str
    role: str
    at: dict
    source: str
    evidence: str = "planned"
    performance: str = "unknown"
    guidance: str = "unknown"
    scope: str = ""
    scope_id: str = ""
    support: str = ""
    reason: str = ""
    unresolved: bool = False
    legacy_intro: bool = False
    actions: tuple[str, ...] = ()
    changed_case: bool | None = None
    occurrences: tuple["Event", ...] = ()

    @property
    def week(self):
        return int(self.at["plan"].split("-")[1])


@dataclass
class Demand:
    path: tuple[Event, ...]
    introduction: str
    preparation: str
    severity: str
    earlier: list[Event]
    later: list[Event]
    uncertain: list[Event]
    cycle: bool


@dataclass
class Analysis:
    events: list[Event]
    demands: list[Demand]
    plans: dict


def load_course():
    intrinsic = export_nickel(CURRICULUM / "prerequisites.ncl")["intrinsic"]
    return analyze(load_plans(), intrinsic)


def annotate(event, record, activity_support=""):
    # Preparation performance has its own vocabulary and eligibility rules.
    event.actions = tuple(knowledge_actions(record).get(event.item, []))
    event.changed_case = record.get("changed-case")
    if "knowledge" in record or event.changed_case is not None or "support" in record:
        event.support = record.get("support", activity_support)
    return event


def tool_event(op, item, role, at, guidance, support=""):
    tools = op["tools"]
    detail = next((d for d in tools.get("details", []) if d["item"] == item), {})
    source = detail.get("source", at["anchor"])
    if "locator" in detail:
        source += " · " + detail["locator"]
    return Event(item, role, at, source, guidance=guidance,
                 scope=detail.get("scope", ""), scope_id=detail.get("scope_id", ""),
                 performance=detail.get("performance", "unknown"),
                 support=detail.get("support", op.get("support", support)),
                 changed_case=op.get("changed-case"))


def scheduled_events(plan):
    def emit(point, item, role):
        guidance = role if role in ("guided", "independent") else "unknown"
        if guidance != "unknown":
            role = "practise"
        return Event(item, role, point, point["anchor"], guidance=guidance,
                     legacy_intro=role == "introduce")

    lecture = plan.get("lecture", {})
    base = dict(plan=plan["id"], location="lecture", anchor=plan["id"] + "/lecture")
    for item in lecture.get("introduce", []):
        yield emit(base, item, "introduce")
    for item in lecture.get("mentioned-tools", []):
        yield emit(base, item, "mention")
    for item in lecture.get("demonstrated-tools", []):
        yield emit(base, item, "demonstrate")
    for ref, exercise in plan.get("exercises", {}).items():
        for item in exercise.get("requires", []):
            yield emit(dict(base, location="lab", exercise=ref.split("//")[-1],
                            timing="entry", anchor=ref), item, "assume")
    for step in lecture.get("activities", []) + plan.get("activities", []):
        anchor = qualify_activity(plan, step)
        point = dict(base, activity=activity_local(anchor), anchor=anchor)
        if "exercise" in step:
            point.update(location="lab", exercise=step["exercise"].split("//")[-1])
        for item, role in step.get("teaching", {}).items():
            yield emit(point, item, role)
        for op in step.get("operations", []):
            learning = dict(operation_learning(op))
            staff = step.get("actor") == "staff"
            demonstration = demonstrates_tool(step, op)
            tools = op.get("tools", [])
            if isinstance(tools, dict):
                at = dict(point, operation=op["id"])
                guidance = op["role"] if op["role"] in ("guided", "independent") else "unknown"
                target = "assume" if op["role"] == "assume" else "practise"
                if demonstration:
                    target = "demonstrate"
                for tool in operation_tools(op):
                    role = target if tool in tools.get("targeted", []) else "mention"
                    yield tool_event(op, tool, role, at, guidance, step.get("support", ""))
            else:
                for tool in tools:
                    learning.setdefault(tool, "demonstrate" if demonstration else "mention")
            for item, role in learning.items():
                event = emit(dict(point, operation=op.get("id", "")), item, role)
                if role == "assume" and op["role"] in ("guided", "independent"):
                    event.guidance = op["role"]
                annotate(event, op, step.get("support", ""))
                if staff and role == "introduce":
                    event.at["actor"] = "staff"
                    event.actions = ()
                yield event
    for check in scheduled_checks(plan):
        point = dict(plan=plan["id"], check=check["id"], anchor=check["id"],
                     location="assessment")
        if check.get("kind") == "Quiz" and "checkpoint" not in check:
            point.update(timing="quiz-start", location="quiz")
            # Draft blueprints identify a broad competency, not an indicator level.
            if "sampling" in check and not any("assesses" in op or op.get("competencies") for op in check["operations"]):
                yield Event(check["competency"], "check", point, check["id"], **check["sampling"])
        guidance = check.get("guidance", "unknown")
        for op in check["operations"]:
            at = dict(point, operation=op["id"])
            for item in check_requirements(op):
                yield annotate(Event(item, "assume", at, check["id"], guidance=guidance), op)
            for item in operation_targets(op):
                details = check["sampling"] if item == check.get("competency") and "sampling" in check else {"guidance": guidance}
                yield annotate(Event(item, "check", at, check["id"], **details), op)
            for tool in operation_tools(op):
                if isinstance(op["tools"], dict):
                    role = "check" if tool in op["tools"].get("targeted", []) else "mention"
                    yield tool_event(op, tool, role, at, guidance)
                else:
                    yield Event(tool, "mention", at, check["id"], guidance=guidance)


def local_evidence(plan):
    """Yield annotations with the point and citation supplied by their owner."""
    ident = plan["id"]
    plan_file = f"design/plans/plan/{ident}/plan.ncl"

    def rows(annotations, source, location, owner=None):
        for annotation in annotations:
            if annotation["role"] == "check":
                raise ValueError(f"Only exercises and quiz questions define checks in {ident}")
            data = annotation.copy()
            at = dict(plan=ident, location=location)
            for key in ("location", "anchor", "timing"):
                if key in data:
                    at[key] = data.pop(key)
            if "locator" in data and "source" in data:
                raise ValueError(f"Conflicting citations at {at}")
            citation = data.pop("source", source)
            if "locator" in data:
                citation += " · " + data.pop("locator")
            if owner and data["evidence"] == "planned":
                guidance = owner.get("role", owner.get("guidance"))
                if guidance in ("guided", "independent"):
                    data.setdefault("guidance", guidance)
            at.setdefault("anchor", at.get("check") or at.get("activity") or at.get("slide") or citation)
            refines = data.pop("refines", False)
            yield Event(**data, at=at, source=citation), refines

    yield from rows(plan.get("practice-evidence", []), plan_file, "lab", plan)
    if "key" in plan:
        swp = export_nickel(CURRICULUM / "swp-evidence.ncl")
        yield from rows(swp.get(plan["key"], []), "design/curriculum/swp-evidence.ncl", "software-project")
    yield from rows(plan.get("exam-evidence", []), "design/assessment/exam.ncl", "exam", plan)
    for reading in plan.get("reading-evidence", []):
        ref = reading["assignment"]
        if ref not in plan.get("readings", []) or ref not in wiki_readings():
            raise ValueError(f"Unknown reading assignment {ref} in {ident}")


def weekly_events(plan):
    """Combine scheduled links and local evidence, applying each refinement once."""
    registry = load_registry(CURRICULUM.parent)
    known = registry["items"] | registry["levels"] | set(registry["tools"].values())
    events = list(scheduled_events(plan))

    def link(event):
        at = event.at
        if "check" in at:
            owner = ("check", at["check"])
        else:
            owner = tuple(at.get(k) for k in ("location", "exercise", "activity", "operation", "timing"))
        return event.evidence, event.item, event.role, owner

    def practice_key(event):
        return (event.item, event.at["location"], event.at.get("timing"), event.evidence,
                event.source, event.scope_id, event.scope, event.guidance, event.performance)

    scheduled = defaultdict(list)
    procedures = set()
    for index, event in enumerate(events):
        scheduled[link(event)].append(index)
        if event.role == "practise" and "operation" in event.at and event.item.startswith("TOOL@"):
            procedures.add(practice_key(event))
    for event, refines in local_evidence(plan):
        at = event.at
        position(plan, at)
        if isinstance(event.item, str) and event.item not in known:
            raise ValueError(f"Unknown evidence item {event.item} at {at}")
        if not refines:
            # During migration a weekly claim may still cite the same procedure.
            if event.role == "practise" and isinstance(event.item, str) and practice_key(event) in procedures:
                continue
            events.append(event)
            continue

        # Only explicit refinements may consume a schedule link. A second
        # prompt at the same point can elicit a different performance.
        indices = scheduled.pop(link(event), []) if isinstance(event.item, str) else []
        if not indices or (len(indices) > 1 and not all(
                "check" in events[i].at and "operation" in events[i].at for i in indices)):
            raise ValueError(f"Expected one unrefined schedule link for {event.item} at {at}")
        for index in indices:
            original = events[index]
            events[index] = replace(
                event, at=original.at | event.at, actions=original.actions,
                changed_case=original.changed_case, support=event.support or original.support,
                guidance=original.guidance if event.guidance == "unknown" else event.guidance,
            )
    return events


def position(plan, point):
    """Partial order within a week. Whole activities span their operations."""
    lecture = plan.get("lecture", {}).get("activities", [])
    lab = plan.get("activities", [])
    exercise = point.get("exercise")
    prefix = exercise_ref(f"LAB-{plan['week']:02}", exercise) if exercise else ""
    if prefix and prefix not in plan.get("exercises", {}):
        raise ValueError(f"Unknown exercise at {point}")
    activity = point.get("activity")
    if activity and prefix:
        activity = activity_ref(prefix, activity)
    if "check" in point:
        checks = {c["id"]: c for c in scheduled_checks(plan)}
        if point["check"] not in checks:
            raise ValueError(f"Unknown scheduled check at {point}")
        check = checks[point["check"]]
        if "operation" in point:
            if point["operation"] not in {op["id"] for op in check["operations"]}:
                raise ValueError(f"Unknown check operation at {point}")
            # All solution steps share their check's position.
            point = point.copy()
            del point["operation"]
        checkpoint = check.get("checkpoint")
        if checkpoint:
            if activity or "operation" in point or "timing" in point or point["location"] not in ("assessment", "lab"):
                raise ValueError(f"Conflicting checkpoint at {point}")
            if prefix and checkpoint != prefix:
                raise ValueError(f"Wrong exercise at {point}")
            index = exercise_ends(lab).get(checkpoint)
            if index is None:
                raise ValueError(f"Unknown checkpoint exercise at {point}")
            # Between activities so even teaching mapped to the entire final
            # activity precedes the question. All its questions share this point.
            return 5, index + 0.5, 0, checkpoint
    timing = point.get("timing")
    if activity:
        if timing not in (None, "unknown"):
            raise ValueError(f"Conflicting timing at {point}")
        for steps, phase in ((lecture, 2), (lab, 5)):
            for index, step in enumerate(steps):
                if step["id"] == activity:
                    if point["location"] in ("lecture", "lab") and (
                            (phase == 2) != (point["location"] == "lecture")):
                        raise ValueError(f"Wrong location at {point}")
                    slug = point.get("operation")
                    ops = step.get("operations", [])
                    if slug is None:
                        op = 0
                    elif isinstance(slug, int):
                        op = slug
                        if op > len(ops):
                            raise ValueError(f"Unknown operation at {point}")
                    else:
                        def matches(o):
                            if slug in (o.get("id"), o.get("key"), operation_slug(o)):
                                return True
                            try:
                                return operation_ref_for_step(plan, step, o) == slug
                            except ValueError:
                                return False
                        positions = [i for i, o in enumerate(ops, 1) if matches(o)]
                        if not positions:
                            raise ValueError(f"Unknown operation at {point}")
                        op = positions[0]
                    if timing == "unknown":
                        return None
                    return phase, index, op, step.get("exercise", prefix)
        raise ValueError(f"Unknown activity at {point}")
    if "operation" in point or (timing == "entry" and not prefix):
        raise ValueError(f"Incomplete point {point}")
    if timing == "unknown":
        return None
    phases = {"before-session": -1, "before-lecture": 0, "quiz-start": 1, "before-lab": 3,
              "entry": 4, "week-end": 6}
    if timing in phases:
        return phases[timing], 0, 0, prefix if timing == "entry" else ""
    if point["location"] == "lecture" and "check" not in point:
        return 2, None, 0, ""
    return None


def compare(left, right):
    if left["plan"] != right["plan"]:
        return -1 if left["plan"] < right["plan"] else 1
    a, b = left["_position"], right["_position"]
    if a is None or b is None:
        return None
    # A before-lecture deadline need not precede the opening quiz.
    if {a[0], b[0]} == {0, 1}:
        return None
    if a[3] and b[3] and a[3] != b[3]:
        return None
    if a[0] == b[0]:
        if None in (a[1], b[1]):
            return None
        if a[1] == b[1] and a[2] != b[2] and not (a[2] and b[2]):
            return None
    return (a[:3] > b[:3]) - (a[:3] < b[:3])


def normalize(event):
    if isinstance(event.item, dict):
        return replace(event, item=event.item["unresolved"], unresolved=True)
    return event


def paths(path, graph):
    last = path[-1]
    cycle = not last.unresolved and any(e.item == last.item for e in path[:-1])
    if len(path) > 1 or last.role in ("assume", "practise", "check"):
        yield path, cycle
    if last.unresolved or cycle or last.role == "mention":
        return
    for edge in graph[last.item]:
        child = Event(**edge, at=last.at, role="assume", evidence=last.evidence)
        yield from paths(path + (normalize(child),), graph)


def prepares(event, need):
    if need.scope_id and event.scope_id != need.scope_id:
        return False
    if need.scope and not need.scope_id:
        return False
    if need.performance == "recognize":
        return event.role in ("introduce", "demonstrate")
    if need.performance == "explain":
        return event.role == "introduce" and not event.legacy_intro
    if need.performance == "procedure":
        return event.role == "demonstrate" or event.performance == "procedure"
    if need.performance in ("apply", "changed-case"):
        if event.role != "practise" or event.guidance == "unknown":
            return False
        if need.performance == "changed-case":
            return event.guidance == "independent" and event.performance in ("apply", "changed-case")
        return event.performance in ("apply", "changed-case")
    return False


def judge(path, cycle, history):
    need = path[-1]
    earlier, later, uncertain = [], [], []
    for event in history:
        if event is path[0] or event.evidence != need.evidence:
            continue
        order = compare(event.at, need.at)
        if order == -1:
            earlier.append(event)
        elif order == 1:
            later.append(event)
        elif order is None:
            uncertain.append(event)

    # The schedule can establish earlier opportunities, never exhaustive coverage.
    intro = prep = severity = "unknown"
    if not (cycle or need.unresolved):
        if any(e.role in ("introduce", "demonstrate") for e in earlier):
            intro = "earlier"
        if any(prepares(e, need) for e in earlier):
            prep = "sufficient"
        if (intro == "earlier" and prep == "sufficient"
                and (need.role == "assume" or need.guidance != "unknown")):
            severity = "ok"
    return Demand(path, intro, prep, severity, earlier, later, uncertain, cycle)


def check_rollups(events):
    """Keep individual occurrences for tracing but judge a target once per check."""
    roots = []
    indices = {}
    for event in events:
        at = event.at
        if event.role != "check" or "operation" not in at or "check" not in at:
            roots.append(event)
            continue
        key = at["plan"], at["check"], event.item, event.evidence
        if key not in indices:
            indices[key] = len(roots)
            roots.append(event)
        else:
            index = indices[key]
            first = roots[index]
            point = first.at.copy()
            point.pop("operation", None)
            roots[index] = replace(
                first, at=point, actions=tuple(dict.fromkeys(first.actions + event.actions)),
                occurrences=(first.occurrences or (first,)) + (event,),
            )
    return roots


def analyze(plans, intrinsic=(), *, event_source=weekly_events):
    by_id = {p["id"]: p for p in plans.values()}
    graph = defaultdict(list)
    for row in intrinsic:
        graph[row["item"]].extend(row["requires"])
    history = defaultdict(list)
    events = []
    for ident, plan in sorted(by_id.items()):
        def locate(point):
            if point["plan"] != ident:
                raise ValueError(f"Expected {ident} at {point}")
            return dict(point, _position=position(plan, point))

        for event in event_source(plan):
            event = normalize(replace(event, at=locate(event.at)))
            events.append(event)
            if event.role in ("introduce", "demonstrate", "practise") and not event.unresolved:
                history[event.item].append(event)

    # Display order only. Eligibility always uses the partial order in compare().
    def display_order(event):
        phase, index, op, _ = event.at["_position"] or (7, 0, 0, "")
        return event.week, phase, -1 if index is None else index, op

    events.sort(key=display_order)
    for opportunities in history.values():
        opportunities.sort(key=display_order)
    demands = []
    for root in check_rollups(events):
        for path, cycle in paths((root,), graph):
            need = path[-1]
            item = None if need.unresolved else need.item
            demands.append(judge(path, cycle, history[item]))
    return Analysis(events, demands, plans)
