"""Course evidence and per-path judgements for both coverage reports."""
from collections import defaultdict
from dataclasses import dataclass, replace

from plans import (
    CURRICULUM, activity_local, activity_ref, exercise_ends, exercise_ref,
    export_nickel, load_plans, load_registry, operation_learning, operation_ref_for_step,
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
    entry: list[dict]
    diagnostics: list[dict]
    cycle: bool


@dataclass
class Analysis:
    events: list[Event]
    demands: list[Demand]
    reviews: dict
    plans: dict


def load_course(directory=CURRICULUM / "reviews"):
    plans = load_plans()
    actions = {}
    ids = {p["id"] for p in plans.values()}
    for file in sorted(directory.glob("*.ncl")):
        if file.stem not in ids:
            raise ValueError(f"Unexpected weekly review {file}")
        actions[file.stem] = export_nickel(file, CURRICULUM / "coverage.ncl")
    intrinsic = export_nickel(CURRICULUM / "prerequisites.ncl")["intrinsic"]
    return analyze(plans, actions, intrinsic)


def annotate(event, record, activity_support=""):
    # Preparation performance has its own vocabulary and eligibility rules.
    event.actions = tuple(record.get("knowledge", {}).get(event.item, []))
    event.changed_case = record.get("changed-case")
    if "knowledge" in record or event.changed_case is not None or "support" in record:
        event.support = record.get("support", activity_support)
    return event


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
            role = op["role"]
            if role == "introduce" or (step.get("actor") == "staff" and role != "assume"):
                role = "demonstrate"
            for tool in op.get("tools", []):
                learning.setdefault(tool, role)
            for item, role in learning.items():
                event = emit(dict(point, operation=op.get("id", "")), item, role)
                if role == "assume" and op["role"] in ("guided", "independent"):
                    event.guidance = op["role"]
                yield annotate(event, op, step.get("support", ""))
    for check in plan.get("checks", []):
        point = dict(plan=plan["id"], check=check["id"], anchor=check["id"],
                     location="assessment")
        refs = check.get("items", []) + check.get("assesses", []) + check.get("tested-tools", [])
        for item in dict.fromkeys(refs):
            event = Event(item, "check", point, check["id"],
                          guidance=check.get("guidance", "unknown"))
            yield annotate(event, check)


def local_evidence(plan):
    """Yield annotations with the point and citation supplied by their owner."""
    ident = plan["id"]
    week = f"{plan['week']:02}"
    plan_file = f"design/plans/plan/{ident}/plan.ncl"
    lecture_file = f"lectures/lecture-{week}/session.ncl"
    lab_file = f"labs/lab-{week}/lab/lab.ncl"

    def rows(owner, source, location, field="teaching-evidence", **point):
        for annotation in owner.get(field, []):
            data = annotation.copy()
            at = dict(plan=ident, location=location, **point)
            for key in ("location", "anchor", "timing"):
                if key in data:
                    if key in point:
                        raise ValueError(f"Conflicting {key} at {point}")
                    at[key] = data.pop(key)
            if "locator" in data and "source" in data:
                raise ValueError(f"Conflicting citations at {at}")
            citation = data.pop("source", source)
            if "locator" in data:
                citation += " · " + data.pop("locator")
            if data["evidence"] == "planned":
                guidance = owner.get("role", owner.get("guidance"))
                if guidance in ("guided", "independent"):
                    data.setdefault("guidance", guidance)
            at.setdefault("anchor", at.get("check") or at.get("activity") or at.get("slide") or citation)
            refines = data.pop("refines", False)
            yield Event(**data, at=at, source=citation), refines

    yield from rows(plan, plan_file, "lab", "check-evidence")
    yield from rows(plan, "design/curriculum/swp-evidence.ncl", "software-project", "swp-evidence")
    yield from rows(plan, "design/assessment/exam.ncl", "exam", "exam-evidence")
    lecture = plan.get("lecture", {})
    for slide in lecture.get("slides", []):
        yield from rows(slide, lecture_file, "lecture", slide=slide["id"])
    lab = plan.get("lab", {})
    yield from rows(lab, lab_file, "lab")
    sources = {}
    for ref, exercise in plan.get("exercises", {}).items():
        key = ref.split("//")[-1]
        sources[ref] = f"labs/lab-{week}/lab/exercises/exercise-{key[-2:]}/exercise.ncl"
        yield from rows(exercise, sources[ref], "lab", exercise=key)
    for step in lecture.get("activities", []) + plan.get("activities", []):
        point = dict(activity=activity_local(step["id"]))
        source, location = lecture_file, "lecture"
        if "exercise" in step:
            ref = step["exercise"]
            point["exercise"] = ref.split("//")[-1]
            source, location = sources[ref], "lab"
        yield from rows(step, source, location, **point)
        for op in step.get("operations", []):
            yield from rows(op, source, location, **point, operation=op["id"])
    lab_checks = {check["id"] for check in lab.get("checks", [])}
    for check in plan.get("checks", []):
        source = lab_file if check["id"] in lab_checks else plan_file
        point = dict(check=check["id"])
        if "checkpoint" in check:
            ref = check["checkpoint"]
            source = sources[ref]
            point["exercise"] = ref.split("//")[-1]
        yield from rows(check, source, "lab", **point)

    for reading in plan.get("reading-evidence", []):
        ref = reading["assignment"]
        if ref not in plan.get("readings", []) or ref not in wiki_readings():
            raise ValueError(f"Unknown reading assignment {ref} in {ident}")
        source = f"wiki/{wiki_readings()[ref]['page']} · {reading['passage']}"
        yield from rows(reading, source, "reading", assignment=ref, timing=reading["completion"])

    if quiz := plan.get("quiz"):
        if quiz != f"QUIZ-{week}":
            raise ValueError(f"Wrong quiz {quiz} for {ident}")
        source = f"assessment/quizzes/quiz/{quiz}.ncl"
        spec = export_nickel(CURRICULUM.parents[1] / source, CURRICULUM.parent / "assessment/quiz.ncl")
        for index, question in enumerate(spec["checks"], 1):
            if "sampling" in question:
                at = dict(plan=ident, location="quiz", timing="quiz-start",
                          anchor=f"{quiz} check {index}")
                yield Event(question["competency"], "check", at, f"{source} · check {index}",
                            **question["sampling"]), False


def weekly_events(plan):
    """Resolve one plan independently of the legacy weekly review files."""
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

    scheduled = defaultdict(list)
    for index, event in enumerate(events):
        scheduled[link(event)].append(index)
    for event, refines in local_evidence(plan):
        at = event.at
        position(plan, at)
        if isinstance(event.item, str) and event.item not in known:
            raise ValueError(f"Unknown evidence item {event.item} at {at}")
        if not refines:
            events.append(event)
            continue

        # Only explicit refinements may consume a schedule link. A second
        # prompt at the same point can elicit a different performance.
        indices = scheduled.pop(link(event), []) if isinstance(event.item, str) else []
        if len(indices) != 1:
            raise ValueError(f"Expected one unrefined schedule link for {event.item} at {at}")
        index, = indices
        original = events[index]
        events[index] = replace(event, actions=original.actions, changed_case=original.changed_case,
                                support=event.support or original.support,
                                guidance=original.guidance if event.guidance == "unknown" else event.guidance)
    return events


def mapped_events(review):
    for row in review.get("events", []):
        yield Event(**row)
    for op in review.get("operations", []):
        for edge in op["requires"]:
            yield Event(**edge, role="assume", at=op["at"], evidence=op["evidence"],
                        guidance=op["guidance"], support=op["support"])
    for reading in review.get("readings", []):
        point = reading["completion"]
        for row in reading["teaches"]:
            yield Event(**row, at=point, evidence=reading["evidence"],
                        source=reading["assignment"] + " · " + reading["passage"])
        for edge in reading["requires"]:
            yield Event(**edge, role="assume", at=point, evidence=reading["evidence"])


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
        checks = {c["id"]: c for c in plan.get("checks", [])}
        if point["check"] not in checks:
            raise ValueError(f"Unknown scheduled check at {point}")
        checkpoint = checks[point["check"]].get("checkpoint")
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


def judge(path, cycle, history, boundaries, entries, diagnostics):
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

    covered = need.at["_position"] is not None and any(row["status"] == "complete" and (
        row["through"] == need.at or compare(need.at, row["through"]) in (-1, 0))
        for row in boundaries)
    covered &= not any(row["status"] != "complete" and
                       row["through"]["plan"] <= need.at["plan"] for row in boundaries)
    entries = [row for row in entries if need.scope_id and row["scope_id"] == need.scope_id]
    diagnostics = [row for row in diagnostics if need.scope_id and row["scope_id"] == need.scope_id]
    justified = bool(entries)
    intro = prep = severity = "unknown"

    def introduced(events):
        return any(e.role in ("introduce", "demonstrate") for e in events)

    if not (cycle or need.unresolved):
        if introduced(earlier):
            intro = "earlier"
        elif justified:
            intro = "assumed on entry"
        elif covered and not introduced(uncertain):
            intro = "late" if introduced(later) else "missing"

        independent = need.guidance == "independent"
        candidates = [e for e in earlier if prepares(e, need)]
        if candidates:
            prep = "sufficient"
        elif (covered and not justified and need.performance != "unknown"
              and not any(prepares(e, need) for e in uncertain)
              and not any(e.legacy_intro and need.performance in ("explain", "procedure")
                          for e in earlier + uncertain)
              and not any(e.role == "practise" and
                          (e.performance == "unknown" or e.guidance == "unknown")
                          for e in earlier + uncertain)):
            prep = "insufficient"

        if intro in ("late", "missing") and (need.role != "practise" or independent):
            severity = "error"
        elif need.role == "check" and independent and prep == "insufficient":
            severity = "error"
        elif (need.role == "practise" and independent and covered
              and not any(e.guidance == "guided" and e.role == "practise"
                          for e in earlier + uncertain)
              and not any(e.guidance == "unknown" and e.role == "practise"
                          for e in earlier + uncertain)):
            severity = "warning"
        elif (intro != "unknown" and prep != "unknown"
              and (need.role == "assume" or need.guidance != "unknown")):
            severity = "warning" if prep == "insufficient" else "ok"
    return Demand(path, intro, prep, severity, earlier, later, uncertain,
                  entries, diagnostics, cycle)


def analyze(plans, actions, intrinsic=()):
    by_id = {p["id"]: p for p in plans.values()}
    graph = defaultdict(list)
    for row in intrinsic:
        graph[row["item"]].extend(row["requires"])
    history = defaultdict(list)
    boundaries = defaultdict(list)
    entries = defaultdict(list)
    diagnostics = defaultdict(list)
    events = []
    if actions.keys() - by_id.keys():
        raise ValueError("Review without a matching plan")
    judgments = {ident: p["coverage"] for ident, p in by_id.items() if "coverage" in p}
    for ident, plan in sorted(by_id.items()):
        review = judgments.get(ident, {})

        def locate(point):
            if point["plan"] != ident:
                raise ValueError(f"Expected {ident} at {point}")
            return dict(point, _position=position(plan, point))

        for row in review.get("entry", []):
            entries[row["item"]].append(row)
        for row in review.get("diagnostics", []):
            diagnostics[row["item"]].append(row)
        for row in review.get("reviews", []):
            boundary = dict(row, through=locate(row["through"]))
            for item in row.get("items", []):
                boundaries[item, row["evidence"]].append(boundary)
        for event in [*scheduled_events(plan), *mapped_events(actions.get(ident, {}))]:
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
    for root in events:
        for path, cycle in paths((root,), graph):
            need = path[-1]
            item = None if need.unresolved else need.item
            demands.append(judge(path, cycle, history[item], boundaries[item, need.evidence],
                                 entries[item], diagnostics[item]))
    return Analysis(events, demands, judgments, plans)
