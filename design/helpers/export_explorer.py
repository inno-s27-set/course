"""Project public course evidence into the versioned offline explorer contract."""
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
import json
from pathlib import Path

from competency_model import load_competencies
from course_coverage import prepares
from course_evidence import CourseEvidence
from explorer.contract import typescript, validate
from plans import (HELPERS, check_format, competency_page, qualify_activity, scheduled,
                   scheduled_checks, wiki_path)
from render.render_assessment import classification, comparison
from exercise_trace import lab_indexes, trace
from render.weekly_intent import keys
from render.progression import KNOWLEDGE, alignment, knowledge_findings

TYPES = HELPERS / "explorer/dataset.ts"


def stable_id(*parts):
    return sha256(json.dumps(parts, separators=(",", ":")).encode()).hexdigest()[:24]


def snapshot(course, db):
    entities, relations, decisions, checks, weeks = [], [], [], [], []

    def entity(ref, kind, title, source):
        entities.append(dict(id=ref, kind=kind, title=title, source=source))

    def link(origin, kind, target, performance="", reason=""):
        relations.append(dict(origin=origin, kind=kind, target=target,
                              performance=performance, reason=reason))

    unresolved = {}

    def endpoint(item):
        if isinstance(item, str):
            return item
        label = item["unresolved"]
        if label not in unresolved:
            ref = "unresolved-" + stable_id(label)
            entity(ref, "unresolved", label, "design/views/preparation.md")
            unresolved[label] = ref
        return unresolved[label]

    for topic in course.catalogue["topics"]:
        entity(topic["id"], "topic", topic["title"], "wiki/" + topic["page"])
        # The teaching matrix covers concepts and principles only.
        for ref in topic["members"]:
            if ref.startswith("TOOL@") and ref in course.catalogue["course-terms"]:
                link(topic["id"], "member", ref)
    for ref, kind, title in db.execute("SELECT id, kind, title FROM term ORDER BY id"):
        entity(ref, kind, title, wiki_path(ref).removeprefix("../"))
        if ref.startswith(KNOWLEDGE):
            entry = course.knowledge["by-id"].get(ref, {})
            expected = entry.get("expectation", "omitted")
            status = expected if isinstance(expected, str) else "proposed" if entry.get("proposed") else "agreed"
            findings = list(knowledge_findings(entry.get("expectation", "pending"), entry)) if entry else []
            decisions.append(dict(item=ref, status=status, actions=expected if isinstance(expected, list) else [],
                                  entry="", minimum="", target="", findings=findings))
    for topic, ref in db.execute("SELECT topic, item FROM membership ORDER BY topic, item"):
        link(topic, "member", ref)

    performances = defaultdict(list)
    for event in course.scheduled.events:
        if event.item.startswith("LVL@"):
            performances[event.item.rsplit("/", 1)[0]].append(event)
    for ref, record in sorted(course.records.items()):
        page = "design/competencies/cmp/" + competency_page(ref)
        entity(ref, "competency", record["title"], page)
        for key, indicator in sorted(record["indicators"].items()):
            ident = indicator["id"]
            entity(ident, "indicator", indicator["action"], page)
            link(ref, "indicator", ident)
            expected = indicator["expectations"]
            decisions.append(dict(item=ident, status="proposed", actions=[], entry=expected["entry"],
                                  minimum=expected["minimum"], target=expected["target"],
                                  findings=alignment(indicator, performances[f"LVL@{ref}//{key}"])))
            for name, level in sorted(indicator["levels"].items()):
                entity(level["id"], "level", f"{name} · {level['performance']}", page)
                link(ident, "level", level["id"])
                for tool in level.get("tools", []):
                    link(level["id"], "uses", tool)
    for row in course.intrinsic:
        for need in row["requires"]:
            link(row["item"], "requires", endpoint(need["item"]), need.get("performance", "unknown"),
                 need["reason"])

    plans = {key: p["id"] for key, p in course.plans.items()}
    titles = dict(db.execute("SELECT id, title FROM item WHERE kind IN ('Competency', 'Draft')"))
    background = []
    classifications = load_competencies()
    prompts = {c["id"]: c for plan in course.plans.values() for c in scheduled_checks(plan)}
    by_week = {}
    owners = set()
    for key, plan in sorted(course.plans.items(), key=lambda pair: pair[1]["week"]):
        week, number = plan["id"], plan["week"]
        by_week[number] = week
        directory = f"design/plans/plan/{week}/"
        entity(week, "week", f"Week {number} · {titles[key]}", directory + "README.md")
        weeks.append(dict(id=week, number=number, key=key, status=plan.get("status", "unknown"),
                          reviewed=sorted(plan.get("reviewed-items", []))))
        for earlier in plan.get("requires", []):
            link(week, "sequence", plans[earlier])
        for claim in plan.get("inputs", {}).get("assumed", {}).get("background", []):
            background.append(dict(week=week, item=endpoint(claim["item"]), scope=claim["scope"], source=claim["source"]))
        for ref, exercise in sorted(plan.get("exercises", {}).items()):
            entity(ref, "exercise", exercise["title"], directory + "activities.md")
            link(week, "contains", ref)
        activities = {step["id"]: qualify_activity(plan, step) for step in scheduled(plan)}
        for step in scheduled(plan):
            ref = qualify_activity(plan, step)
            owners.add(ref)
            entity(ref, "activity", step["task"], directory + "activities.md")
            link(step.get("exercise", week), "contains", ref)
            for earlier in step.get("requires", []):
                link(ref, "sequence", activities[earlier])
    # The public catalogue also covers draft sessions with timed tasks
    # that have no operation-level schedule. Never export check bodies.
    known = {e["id"] for e in entities}
    catalogue = [dict(item=ref, description=performance, gap=gap, minutes=0)
                 for ref, gap, performance in db.execute("SELECT id, gap, performance FROM cmp ORDER BY id")]
    for ref, number, kind, title, body, minutes, minima, activities, assessed in db.execute("""
            SELECT i.id,i.week,i.kind,i.title,i.body,i.minutes,c.minima,c.activities,c.checks
            FROM item i LEFT JOIN coverage c ON i.id=c.id
            WHERE i.kind != 'Check' ORDER BY i.week,i.rowid"""):
        week = by_week[number]
        ident = plans.get(ref, ref)
        if ident not in known:
            entity(ident, "activity", title, f"design/plans/plan/{week}/activities.md")
            link(week, "contains", ident)
        gap = ""
        if kind == "Competency":
            gap = "Partial minimum" if minima else "No individual minimum"
            if not activities or not assessed:
                gap += " · Missing practice or check"
        catalogue.append(dict(item=ident, description=body, gap=gap, minutes=minutes or 0))
    progression = [dict(item=ref, week=plans[key], stage=stage, detail=detail, source=source or "")
                   for ref, key, stage, detail, source in db.execute("SELECT * FROM progression ORDER BY rowid")]

    # Include checks with no mapped operations. Never read the item's body,
    # question text, answer, private source path or solution operation slug.
    for ref, number, title, status, evidence, checkpoint, gap in db.execute("""
            SELECT i.id, i.week, i.title, i.status, i.evidence, p.checkpoint,
                   EXISTS(SELECT 1 FROM operation WHERE owner=i.id AND review_gap)
            FROM item i JOIN prompt p ON p.id=i.id ORDER BY i.week, i.id"""):
        week = by_week[number]
        owners.add(ref)
        entity(ref, "check", title, f"design/plans/plan/{week}/evidence.md")
        link(week, "contains", ref)
        if checkpoint:
            link(ref, "checkpoint", checkpoint)
        prompt = prompts[ref]
        checks.append(dict(id=ref, status=status, evidence=evidence, reviewGap=bool(gap),
                           classification=classification(prompt, classifications), format=check_format(prompt),
                           guidance=prompt.get("guidance", "unknown")))
    for cmp, item in db.execute("SELECT cmp, item FROM mapping ORDER BY cmp, item"):
        link(cmp, "mapped", plans.get(item, item))

    events, findings = [], []
    event_ids, repeats = {}, Counter()
    # index_schedule inserts occurrences in preparation display order. Use its
    # joins for actors and operation ordinals, never for unrestricted prose.
    rows = db.execute("SELECT actor, operation_order FROM evidence ORDER BY display_order")
    for event, (actor, ordinal) in zip(course.preparation.events, rows, strict=True):
        at = event.at
        week = at["plan"]
        owner = at["anchor"] if at["anchor"] in owners else week
        item = endpoint({"unresolved": event.item}) if event.unresolved else event.item
        identity = (week, owner, ordinal, at["location"], item, event.role, at.get("level"), event.evidence)
        repeats[identity] += 1
        ident = stable_id(*identity, repeats[identity])
        event_ids[id(event)] = ident
        events.append(dict(id=ident, week=week, owner=owner, operation=ordinal or 0,
                           location=at["location"], orderKnown=at["_position"] is not None,
                           actor=actor or "unknown", item=item, level=at.get("level", ""),
                           role=event.role, actions=list(event.actions), performance=event.performance,
                           guidance=event.guidance, support=event.support if at["location"] in ("lecture", "lab") else "",
                           evidence=event.evidence, changedCase={None: "unknown", True: "yes", False: "no"}[event.changed_case]))

    def ids(events):
        return [event_ids[id(e)] for e in events]

    for demand in course.preparation.demands:
        root = demand.path[0]
        # Reuse the report's match rule. Paths are already bounded at cycles.
        steps = [" · ".join(filter(None, (e.performance, e.scope_id, e.scope, e.reason, e.source)))
                 for e in demand.path[1:]]
        comparisons = []
        if len(demand.path) == 1 and root.role == "check" and not root.item.startswith("TOOL@"):
            comparisons = [" · ".join(filter(None, (action, comparison(course, root, action))))
                           for _, action in keys(root)]
        matches = [e for e in demand.earlier if not demand.cycle and prepares(e, demand.path[-1])]
        findings.append(dict(steps=steps, matches=ids(matches), comparisons=comparisons,
                             triggers=ids(root.occurrences or [root]),
                             path=[unresolved[e.item] if e.unresolved else e.item for e in demand.path],
                             introduction=demand.introduction, preparation=demand.preparation,
                             severity=demand.severity, cycle=demand.cycle,
                             earlier=ids(demand.earlier), later=ids(demand.later), uncertain=ids(demand.uncertain)))
    boundaries = [dict(owner=use.source, item=item, role=use.role, status=status, order=use.order or 0)
                  for item, use, status, _ in trace(course.plans, lab_indexes(course.plans))]
    return dict(version=3, boundaries=boundaries, background=background, catalogue=catalogue,
                progression=progression, entities=entities, relations=relations, decisions=decisions, weeks=weeks,
                checks=checks, events=events, findings=findings,
                mappings=[dict(week=w, item=i, role=r) for w, i, r in sorted(course.mapped)])


def build(course):
    with course.database() as db:
        data = snapshot(course, db)
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"), sort_keys=True) + "\n"
    validate(payload)
    return payload


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Write a standalone snapshot for inspection")
    parser.add_argument("--check", action="store_true", help="Check generated types and optionally an existing snapshot")
    parser.add_argument("--student", action="store_true", help="Export the separate student snapshot")
    args = parser.parse_args()
    course = CourseEvidence.load()
    if args.student:
        from explorer import student
        outputs = {student.TYPES: student.types()}
        payload = student.build(course)
    else:
        outputs = {TYPES: typescript()}
        payload = build(course)
    if args.output:
        outputs[args.output] = payload
    for path, text in outputs.items():
        if args.check:
            if not path.is_file() or path.read_text() != text:
                parser.error(f"Stale {path}. Run export_explorer.py")
        else:
            path.write_text(text)


if __name__ == "__main__":
    main()
