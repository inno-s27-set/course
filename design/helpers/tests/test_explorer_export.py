"""Check the actual public payload against the internal course evidence."""
from collections import Counter
from copy import deepcopy
import json

import pytest

from course_evidence import CourseEvidence
from explorer.contract import typescript, validate
from export_explorer import TYPES, build
from plans import HELPERS, scheduled_checks


@pytest.fixture(scope="module")
def export():
    course = CourseEvidence.load()
    payload = build(course)
    return course, payload, validate(payload)


def test_reproducible_build_and_public_sources(export):
    course, payload, data = export
    assert build(CourseEvidence(deepcopy(course.plans))) == payload
    assert TYPES.read_text() == typescript()
    assert "export interface Dataset" in typescript()
    for entity in data["entities"]:
        assert (HELPERS.parents[1] / entity["source"].split("#")[0]).is_file()
    assert str(HELPERS.parents[1]) not in payload
    assert {row["id"] for row in data["checks"]} == {
        c["id"] for plan in course.plans.values() for c in scheduled_checks(plan)}
    assert any(check["reviewGap"] for check in data["checks"])


def test_catalogue_lookups_and_progression(export):
    course, _, data = export
    keys = {w["key"]: w["id"] for w in data["weeks"]}
    records = {e["id"] for e in data["entities"]}
    catalogue = {row["item"]: row for row in data["catalogue"]}
    with course.database() as db:
        for ref, kind, body, minutes in db.execute("SELECT id,kind,body,minutes FROM item"):
            ident = keys.get(ref, ref)
            assert ident in records
            if kind == "Check":
                assert ident not in catalogue
            else:
                assert catalogue[ident]["description"] == body
                assert catalogue[ident]["minutes"] == (minutes or 0)
        for ref, gap, performance in db.execute("SELECT id,gap,performance FROM cmp"):
            assert catalogue[ref]["gap"] == gap
            assert catalogue[ref]["description"] == performance
        assert data["progression"] == [
            dict(item=ref, week=keys[key], stage=stage, detail=detail, source=source or "")
            for ref, key, stage, detail, source in db.execute("SELECT * FROM progression ORDER BY rowid")
        ]


def test_memberships_and_sparse_review_scope(export):
    course, _, data = export
    members = [(edge["origin"], edge["target"]) for edge in data["relations"] if edge["kind"] == "member"]
    expected = {(topic["id"], ref) for topic in course.catalogue["topics"]
                for ref in topic["members"] if ref in course.catalogue["course-terms"]}
    assert set(members) == expected and len(members) == len(expected)
    assert max(Counter(ref for _, ref in members).values()) >= 2
    assert {(r["week"], r["item"], r["role"]) for r in data["mappings"]} == course.mapped

    plans = deepcopy(course.plans)
    plan = plans["count"]
    item = next(row["item"] for row in data["mappings"]
                if row["week"] == plan["id"] and row["role"] == "practice"
                and (plan["id"], row["item"], "assume") not in course.mapped)
    assert course.coverage(plan, item, "assume") == "unknown"
    plan["reviewed-items"] = [item]
    reviewed = CourseEvidence(plans)
    assert reviewed.coverage(plan, item, "assume") == "gap"
    assert reviewed.coverage(plan, item, "practice") == "mapped"
    result = validate(build(reviewed))
    assert result["mappings"] == data["mappings"]
    assert next(w["reviewed"] for w in result["weeks"] if w["id"] == plan["id"]) == [item]


def test_ordered_events_and_demand_rollups(export):
    course, _, data = export
    ids = {}
    labels = {e["id"]: e["title"] for e in data["entities"] if e["kind"] == "unresolved"}
    assert labels
    for event, row in zip(course.preparation.events, data["events"], strict=True):
        ids[id(event)] = row["id"]
        assert labels.get(row["item"], row["item"]) == event.item
        assert row["week"] == event.at["plan"]
        assert row["actions"] == list(event.actions)
        assert row["guidance"] == event.guidance
        assert row["level"] == event.at.get("level", "")
        assert row["performance"] == event.performance
    assert any(len(row["triggers"]) > 1 for row in data["findings"])
    for demand, row in zip(course.preparation.demands, data["findings"], strict=True):
        root = demand.path[0]
        assert row["triggers"] == [ids[id(e)] for e in root.occurrences or [root]]
        assert [labels.get(ref, ref) for ref in row["path"]] == [e.item for e in demand.path]
        assert row["severity"] == demand.severity
        for field in ("earlier", "later", "uncertain"):
            assert row[field] == [ids[id(e)] for e in getattr(demand, field)]


def test_private_inputs_cannot_change_shared_public_records(export):
    course, payload, data = export
    plans = deepcopy(course.plans)
    quiz = {e["item"] for e in data["events"] if e["location"] == "quiz"}
    assert quiz.intersection(e["item"] for e in data["events"] if e["location"] == "lab")
    private = dict(prompt="HIDDEN_PROMPT", expected="HIDDEN_KEY", answers="HIDDEN_ANSWERS",
                   student="HIDDEN_STUDENT", credentials="HIDDEN_PASSWORD", source="/home/private/quiz.ncl",
                   **{"ta-instructions": "HIDDEN_TA"})
    for plan in plans.values():
        for check in scheduled_checks(plan):
            check.update(private)
            for op in check["operations"]:
                op.update(action="HIDDEN_SOLUTION", result="HIDDEN_OUTCOME")
            if "sampling" in check:
                check["sampling"].update(scope="HIDDEN_SCOPE", support="HIDDEN_HINT")
    assert build(CourseEvidence(plans)) == payload


@pytest.mark.parametrize("collection,key,value", [
    ("events", "operation", True), ("events", "guidance", "invalid"),
    ("events", "actions", [1]), ("events", "item", "unknown"),
    ("entities", "source", "design/../../private.md"), ("entities", "source", "/tmp/course.md"),
    ("entities", "source", "javascript:alert(1)"), ("entities", "secret", "private"),
    ("relations", "target", "lost"), ("findings", "earlier", ["lost"]),
])
def test_invalid_wire_data(export, collection, key, value):
    data = json.loads(export[1])
    data[collection][0][key] = value
    with pytest.raises(ValueError):
        validate(json.dumps(data))


def test_duplicates_and_version(export):
    data = json.loads(export[1])
    for collection in ("entities", "events", "weeks", "checks"):
        data[collection].append(data[collection][0])
        with pytest.raises(ValueError, match="duplicate"):
            validate(json.dumps(data))
        data[collection].pop()
    data["version"] = 1
    with pytest.raises(ValueError, match="version"):
        validate(json.dumps(data))


def test_paths_and_assessment_use_report_judgments(export):
    from competency_model import load_competencies
    from course_coverage import prepares
    from render.render_assessment import classification, comparison
    from render.render_prerequisites import lab_indexes, trace
    from render.weekly_intent import keys

    course, _, data = export
    ids = {id(event): row["id"] for event, row in zip(course.preparation.events, data["events"], strict=True)}
    for demand, row in zip(course.preparation.demands, data["findings"], strict=True):
        assert row["matches"] == [ids[id(e)] for e in demand.earlier
                                  if not demand.cycle and prepares(e, demand.path[-1])]
        for step, citation in zip(demand.path[1:], row["steps"], strict=True):
            assert step.source in citation and step.reason in citation
        root = demand.path[0]
        if len(demand.path) == 1 and root.role == "check" and not root.item.startswith("TOOL@"):
            assert len(row["comparisons"]) == len(list(keys(root)))
            for (_, action), text in zip(keys(root), row["comparisons"], strict=True):
                assert comparison(course, root, action) in text
    prompts = {c["id"]: c for plan in course.plans.values() for c in scheduled_checks(plan)}
    classes = load_competencies()
    for check in data["checks"]:
        assert check["classification"] == classification(prompts[check["id"]], classes)
    assert [(b["owner"], b["item"], b["status"]) for b in data["boundaries"]] == [
        (use.source, item, status) for item, use, status, _ in trace(course.plans, lab_indexes(course.plans))]
    assert any(r["kind"] == "sequence" and r["origin"].startswith("ACT@") for r in data["relations"])
