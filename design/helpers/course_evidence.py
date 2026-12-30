"""Build-time evidence shared by reports and explorer queries. Contains private inputs."""
from contextlib import closing, contextmanager
from functools import cached_property
import json
from typing import NamedTuple

from competency_model import load_competencies, model
from course_coverage import analyze, scheduled_events, weekly_events
from plans import (
    ACTIVITY_ROLES, CURRICULUM, activity_operations, check_format, check_requirements,
    check_targets, export_nickel, item_folder, load_plans, operation_learning,
    operation_ref_for_step, qualify_activity, scheduled, scheduled_checks, wiki_catalog,
)
from render.render_competency_records import generate as competency_records


def topic_memberships(catalog=None):
    if catalog is None:
        catalog = wiki_catalog()
    members = {}
    for topic in catalog["topics"]:
        refs = [ref for ref in topic["members"] if ref in catalog["course-terms"] and item_folder(ref)]
        if refs:
            members[topic["id"]] = refs
    return members


class TeachingRow(NamedTuple):
    source: str
    refs: list[str]
    anchor: str
    label: str
    column: str
    guidance: str
    operation: str = ""
    operation_index: int = 0


def teaching_rows(plan):
    rows = []

    def row(source, refs, anchor, label, column, guidance="", operation="", operation_index=0):
        rows.append(TeachingRow(source, refs, anchor, label, column, guidance, operation, operation_index))

    lecture = plan.get("lecture", {})
    if "introduce" in lecture:
        row("Lecture", lecture["introduce"], "teaching-links",
            "Exposure", "introduce")
    for step in scheduled(plan):
        teaching = step.get("teaching", {})
        grouped = {}
        for ref, role in teaching.items():
            grouped.setdefault(role, []).append(ref)
        for role, refs in grouped.items():
            row(step["id"], refs, "activity-schedule", *ACTIVITY_ROLES[role])
        for number, op in enumerate(activity_operations(step), 1):
            for ref, role, _ in operation_learning(op):
                label, column, guidance = ACTIVITY_ROLES[role]
                if role == "assume" and ref.startswith("LVL@") and op["role"] in ("guided", "independent"):
                    guidance = op["role"]
                    label += f" ({guidance})"
                row(step["id"], [ref], "operations-and-tools", f"{number}. {label}",
                    column, guidance, operation_ref_for_step(plan, step, op), number)
    for check in scheduled_checks(plan):
        items, levels = check_targets(check)
        guidance = check.get("guidance", "unknown")
        if guidance not in ("guided", "independent", "unknown"):
            raise ValueError(f"Invalid guidance for {check['id']}")
        label = check_format(check)
        anchor = "overview" if check.get("kind") == "Quiz" else "assessment-coverage"
        for number, op in enumerate(check["operations"], 1):
            if required := check_requirements(op):
                row(check["id"], required, anchor, f"{number}. Assumed prerequisite ({guidance})",
                    "assume", guidance, op["id"], number)
        if items or levels:
            row(check["id"], items + (levels or []), anchor,
                f"{label} ({guidance})", "assessment", guidance)
    return rows


class CourseEvidence:
    """One build from resolved plans. Treat the inputs as immutable after construction."""

    def __init__(self, plans):
        self.plans = plans

    @classmethod
    def load(cls):
        return cls(load_plans())

    @cached_property
    def catalogue(self):
        return wiki_catalog()

    @cached_property
    def members(self):
        return topic_memberships(self.catalogue)

    @cached_property
    def records(self):
        return competency_records(check=True)

    @cached_property
    def knowledge(self):
        return export_nickel(CURRICULUM / "knowledge.ncl")

    @cached_property
    def intrinsic(self):
        return export_nickel(CURRICULUM / "prerequisites.ncl")["intrinsic"]

    @cached_property
    def preparation(self):
        return analyze(self.plans, self.intrinsic)

    @cached_property
    def weekly(self):
        def teaching(plan):
            # External project and exam expectations are not weekly teaching.
            return (e for e in weekly_events(plan) if e.at["location"] not in ("software-project", "exam"))

        return analyze(self.plans, self.intrinsic, event_source=teaching)

    @cached_property
    def scheduled(self):
        return analyze(self.plans, event_source=scheduled_events)

    @cached_property
    def teaching(self):
        return {p["id"]: teaching_rows(p) for p in self.plans.values()}

    def teaching_minutes(self, plan):
        sources = {r.source for r in self.teaching[plan["id"]]
                   if r.column in ("introduce", "practice") and r.anchor != "teaching-links"}
        return sum(step["minutes"] for step in scheduled(plan)
                   if step["id"] in sources and step.get("minutes") is not None)

    @cached_property
    def mapped(self):
        return {(ident, ref, row.column) for ident, rows in self.teaching.items()
                for row in rows for ref in row.refs}

    def coverage(self, plan, item, column):
        """Absence is meaningful only for the reviewed item and week."""
        if (plan["id"], item, column) in self.mapped:
            return "mapped"
        return "gap" if item in plan.get("reviewed-items", []) else "unknown"

    @contextmanager
    def database(self):
        """Extend the existing review database for the duration of a build."""
        with closing(model(self.plans, self.plans["count"], load_competencies(),
                           records=self.records)) as db:
            self.index_schedule(db)
            self.index_catalogue(db)
            yield db

    def index_catalogue(self, db):
        db.executescript("""
            CREATE TABLE term(id TEXT PRIMARY KEY, kind TEXT, title TEXT, page TEXT);
            CREATE TABLE knowledge(item TEXT PRIMARY KEY, expectation TEXT, proposed INTEGER);
            CREATE TABLE indicator(cmp TEXT REFERENCES cmp, key TEXT, entry TEXT,
                                   minimum TEXT, target TEXT, PRIMARY KEY(cmp,key));
            CREATE TABLE level(id TEXT PRIMARY KEY, cmp TEXT, indicator TEXT, name TEXT,
                               FOREIGN KEY(cmp,indicator) REFERENCES indicator);
        """)
        db.executemany("INSERT INTO term VALUES(?,?,?,?)",
                       ((ref, term["kind"], term["title"], term["page"])
                        for ref, term in self.catalogue["course-terms"].items()))
        db.executemany("INSERT INTO knowledge VALUES(?,?,?)",
                       ((ref, json.dumps(entry["expectation"]) if "expectation" in entry else None,
                         entry.get("proposed")) for ref, entry in self.knowledge["by-id"].items()))
        for ref, record in self.records.items():
            for key, indicator in record["indicators"].items():
                expected = indicator["expectations"]
                db.execute("INSERT INTO indicator VALUES(?,?,?,?,?)",
                           (ref, key, expected["entry"], expected["minimum"], expected["target"]))
                db.executemany("INSERT INTO level VALUES(?,?,?,?)",
                               ((level["id"], ref, key, name)
                                for name, level in indicator["levels"].items()))

    def index_schedule(self, db):
        """Keep durations, checks and operation order independent of target multiplicity."""
        db.executescript("""
            CREATE TABLE plan(id TEXT PRIMARY KEY, week INTEGER UNIQUE, status TEXT,
                              assumptions TEXT, outcomes TEXT, source TEXT);
            CREATE TABLE activity(id TEXT PRIMARY KEY, plan TEXT REFERENCES plan, ordinal INTEGER,
                                  actor TEXT, minutes INTEGER, source TEXT);
            CREATE TABLE prompt(id TEXT PRIMARY KEY, plan TEXT REFERENCES plan, checkpoint TEXT,
                                guidance TEXT, source TEXT);
            CREATE TABLE operation(id TEXT PRIMARY KEY, owner TEXT, ordinal INTEGER,
                                   role TEXT, review_gap INTEGER);
            CREATE TABLE membership(topic TEXT, item TEXT, PRIMARY KEY(topic,item));
            CREATE TABLE reviewed(plan TEXT REFERENCES plan, item TEXT, PRIMARY KEY(plan,item));
            CREATE TABLE occurrence(
                plan TEXT REFERENCES plan, anchor TEXT, operation TEXT, item TEXT, role TEXT,
                actions TEXT, guidance TEXT, evidence TEXT, unresolved INTEGER,
                position TEXT, scope TEXT, scope_id TEXT, support TEXT, source TEXT,
                performance TEXT, changed_case INTEGER, reason TEXT, point TEXT);
            CREATE VIEW evidence AS
                SELECT e.rowid display_order, e.*, coalesce(json_extract(e.point, '$.actor'), a.actor,
                                    CASE WHEN p.id IS NOT NULL THEN 'student' END) actor,
                       coalesce(a.source, p.source) schedule_source,
                       CASE WHEN r.item IS NOT NULL THEN 1 ELSE 0 END reviewed,
                       o.ordinal operation_order, o.review_gap
                FROM occurrence e LEFT JOIN activity a ON a.id=e.anchor
                LEFT JOIN prompt p ON p.id=e.anchor
                LEFT JOIN operation o ON o.id=e.operation
                LEFT JOIN reviewed r ON r.plan=e.plan AND r.item=e.item;
        """)
        db.executemany("INSERT INTO membership VALUES(?,?)",
                       ((topic, ref) for topic, refs in self.members.items() for ref in refs))

        operation_ids = {}
        for plan in self.plans.values():
            ident, week = plan["id"], plan["week"]
            assumed = plan.get("inputs", {}).get("assumed")
            db.execute("INSERT INTO plan VALUES(?,?,?,?,?,?)",
                       (ident, week, plan.get("status"), json.dumps(assumed) if assumed is not None else None,
                        json.dumps(plan["outcomes"]) if "outcomes" in plan else None,
                        f"design/plans/plan/{ident}/plan.ncl"))
            db.executemany("INSERT INTO reviewed VALUES(?,?)",
                           ((ident, ref) for ref in plan.get("reviewed-items", [])))
            for index, step in enumerate(scheduled(plan), 1):
                aid = qualify_activity(plan, step)
                source = schedule_source(week, step.get("exercise"))
                db.execute("INSERT INTO activity VALUES(?,?,?,?,?,?)",
                           (aid, ident, index, step.get("actor", "student"), step.get("minutes"), source))
                for number, op in enumerate(activity_operations(step), 1):
                    ref = operation_ref_for_step(plan, step, op)
                    operation_ids[aid, op["id"]] = ref
                    db.execute("INSERT INTO operation VALUES(?,?,?,?,?)",
                               (ref, aid, number, op["role"], 0))
            for check in scheduled_checks(plan):
                checkpoint = check.get("checkpoint")
                source = (schedule_source(week, checkpoint) if checkpoint else
                          f"assessment/quizzes/quiz/QUIZ-{week:02}.ncl")
                db.execute("INSERT INTO prompt VALUES(?,?,?,?,?)",
                           (check["id"], ident, checkpoint, check.get("guidance", "unknown"), source))
                for number, op in enumerate(check["operations"], 1):
                    db.execute("INSERT INTO operation VALUES(?,?,?,?,?)",
                               (op["id"], check["id"], number, None, "review-gap" in op))

        for event in self.preparation.events:
            point = event.at.copy()
            position = point.pop("_position")
            operation = point.get("operation")
            operation = operation_ids.get((point["anchor"], operation), operation)
            db.execute("INSERT INTO occurrence VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                       (point["plan"], point["anchor"], operation, event.item,
                        event.role, json.dumps(event.actions), event.guidance, event.evidence,
                        event.unresolved, json.dumps(position) if position is not None else None,
                        event.scope, event.scope_id, event.support, event.source, event.performance,
                        event.changed_case, event.reason, json.dumps(point, sort_keys=True)))


def export_events(db):
    """Internal query for export builders. Select public fields before publication."""
    for row in db.execute("SELECT * FROM evidence ORDER BY plan, anchor, operation, item, role"):
        record = dict(row)
        for key in ("actions", "position", "point"):
            if record[key] is not None:
                record[key] = json.loads(record[key])
        yield record


def schedule_source(week, exercise):
    if exercise:
        key = exercise.split("//")[-1].removeprefix("EX-")
        return f"labs/lab-{week:02}/lab/exercises/exercise-{key}/exercise.ncl"
    return f"lectures/lecture-{week:02}/session.ncl"
