"""Validate SET knowledge decisions and their independent use in weekly plans."""

from contextlib import closing
import json
import sqlite3
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from course_coverage import analyze, scheduled_events
from course_evidence import CourseEvidence, export_events
from labs import index_activities
from plans import (HELPERS, activity_ref, check_targets, export_nickel, knowledge_objectives,
                   load_registry, prepare_check, resolve_exercises, validate_activity, validate_operation)
from render.progression import knowledge_page, occurrences, weekly_outcomes
from render.evidence_text import describe
from render.render_quizzes import render as render_quiz
from render.render_scope import teaching_rows
from render.weekly_intent import weekly_review


CURRICULUM = HELPERS.parent / "curriculum"
VOLUME = "CONCEPT@TOPIC:containers/storage//named-volume"
REUSE = "PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data"
RELATIONSHIP_FIXTURE = HELPERS / "fixtures/relationship-actions.ncl"
RULE = "PRIN@TOPIC:database//latest-accepted-update"
KEY = "CONCEPT@TOPIC:database//composite-key"


def relationship_plan():
    registry = load_registry(HELPERS.parent)
    plan = dict(export_nickel(RELATIONSHIP_FIXTURE), id="PLAN-07", week=7)
    resolve_exercises(plan, HELPERS.parent, registry)
    for step in plan["lecture"]["activities"]:
        validate_activity(step, True, f"ACT@PLAN-07//{step['id']}", registry)
    for question in plan["quiz-questions"]:
        prepare_check(question, registry)
    return plan


def test_relationship_credit_and_timing():
    plan = relationship_plan()
    course = analyze({7: plan})
    question, gap = plan["quiz-questions"]
    checkpoint, = plan["checks"]
    predict, justify = checkpoint["operations"]
    assert check_targets(checkpoint) == ([RULE, KEY], ["LVL@CMP:inspect-stored-state//compare-rows/basic"])
    assert list(knowledge_objectives(predict)) == [f"{RULE} (apply)"]
    assert list(knowledge_objectives(justify)) == [f"{KEY} (explain)", f"{RULE} (explain, apply)"]
    quiz, lab = [d for d in course.demands if d.path[0].item == RULE and d.path[0].role == "check"]
    assert quiz.path[0].source == question["id"] and not quiz.earlier
    assert quiz.path[0].at["timing"] == "quiz-start"
    assert quiz.path[0].actions == ("apply",) and quiz.path[0].guidance == "independent"
    root = lab.path[0]
    assert root.source == checkpoint["id"] and root.guidance == "guided"
    assert root.actions == ("apply", "explain")
    assert [e.at["operation"] for e in root.occurrences] == [predict["id"], justify["id"]]
    exposure, practice = lab.earlier
    assert exposure.actions == () and exposure.support == "Diagram."
    assert practice.actions == ("explain", "apply") and practice.changed_case
    assert practice.guidance == "guided" and practice.support == "Marked rows."
    outcomes = "\n".join(weekly_outcomes(plan))
    assert "explain, apply" in outcomes and "recall" not in outcomes

    query = [e for e in course.events if e.at["operation"].endswith("//query")]
    assert {e.item for e in query} == {KEY, "TOOL@TOPIC:database//psql",
                                       "LVL@CMP:inspect-stored-state//query-psql/basic"}
    assert all(e.role == "assume" for e in query)
    assert not any(e.role == "check" and e.source == gap["id"] for e in course.events)
    row, = [r for r in teaching_rows(plan) if r.source == gap["id"]]
    assert row.column == "assume" and row.refs == [KEY]
    weekly = weekly_review(plan, course)
    prediction, = [line for line in weekly if line.startswith("  - Check") and predict["id"] in line]
    assert prediction.count("Check ·") == 1 and justify["id"] in prediction
    public = "\n".join([*weekly, *occurrences(course, set()), describe(quiz.path[0])])
    for private in ("Private", question["prompt"], gap["operations"][0]["action"]):
        assert private not in public


def test_private_answer_key_distinguishes_required_and_assessed_actions():
    plan = relationship_plan()
    question, gap = plan["quiz-questions"]
    plans = [dict(key=f"week-{n}") for n in range(1, 7)]
    targets = {"week-6": dict(practice=[question["competency"]])}
    answer_key = render_quiz(dict(plan, quiz="QUIZ-07"), plans, targets)
    assert f"Requires {RULE} (recall)" in answer_key
    assert f"Samples {RULE} (apply)" in answer_key
    assert f"Requires {KEY} (recognize)" in answer_key
    assert gap["operations"][0]["review-gap"] in answer_key


class KnowledgeTests(unittest.TestCase):
    def assert_index_matches(self, index, events):
        roles = {"requires": "assume", "introduces": "introduce", "practises": "practise", "checks": "check"}
        entries = index["by-id"] | index["levels"]
        self.assertTrue({e.item for e in events} <= entries.keys())
        for item, entry in entries.items():
            for field, role in roles.items():
                uses = [e for e in events if e.item == item and e.role == role]
                with self.subTest(item=item, field=field):
                    self.assertEqual(
                        [(u["plan"], u["source"], u.get("operation"), u["actions"], u["guidance"],
                          u.get("changed-case"), u.get("actor"), u.get("timing"), u.get("support", ""))
                         for u in entry[field]],
                        [(e.at["plan"], e.source, e.at.get("operation"), list(e.actions), e.guidance,
                          e.changed_case, e.at.get("actor"), e.at.get("timing", "checkpoint" if "check" in e.at else None),
                          e.support if "check" not in e.at else "") for e in uses],
                    )
                if field == "checks":
                    self.assertEqual([(u["plan"], u["source"]) for u in entry["check-sources"]],
                                     list(dict.fromkeys((e.at["plan"], e.source) for e in uses)))

    def test_course_decisions(self):
        from plans import load_plans

        index = export_nickel(CURRICULUM / "knowledge.ncl")
        entries = index["by-id"]
        events = [e for plan in load_plans().values() for e in scheduled_events(plan)
                  if e.item.startswith(("CONCEPT@", "PRIN@", "LVL@"))]
        authored = [key for key in index["order"] if "expectation" in entries[key]]
        terms = [e.item for e in events if not e.item.startswith("LVL@")]
        self.assertEqual(index["order"], list(dict.fromkeys(authored + terms)))
        self.assertEqual(set(index["levels"]), {e.item for e in events if e.item.startswith("LVL@")})
        self.assertEqual(set(entries), set(index["order"]))
        self.assert_index_matches(index, events)

    def test_relationship_index(self):
        with TemporaryDirectory() as directory:
            source = Path(directory) / "index.ncl"
            source.write_text(f'''(import "{CURRICULUM}/knowledge-index.ncl") []
                [{{ id = "PLAN-07", spec = import "{RELATIONSHIP_FIXTURE}" }}]''')
            index = export_nickel(source)
        plan = relationship_plan()
        events = [e for e in scheduled_events(plan) if not e.item.startswith("TOOL@")]
        self.assert_index_matches(index, events)
        rule = index["by-id"][RULE]
        self.assertEqual([use["actions"] for use in rule["introduces"]], [[]])
        self.assertEqual([use["actions"] for use in rule["requires"]], [["recall"]] * 3)
        self.assertEqual([use["actions"] for use in rule["practises"]], [["explain", "apply"]])
        self.assertEqual([use["actions"] for use in rule["checks"]], [["apply"], ["apply"], ["explain", "apply"]])
        self.assertEqual(len(rule["check-sources"]), 2)
        self.assertNotIn("Private", json.dumps(index))

    def test_order_and_missing_decisions(self):
        with TemporaryDirectory() as directory:
            source = Path(directory) / "index.ncl"
            source.write_text(f'''(import "{CURRICULUM}/knowledge-index.ncl")
                [{{ item = "{REUSE}", expectation = "excluded" }}]
                [{{ id = "PLAN-01", spec.lecture = {{
                    introduce = ["{VOLUME}", "{REUSE}"],
                    activities = [{{ id = "trial", teaching."{VOLUME}" = "practise" }}],
                }} }}]''')
            index = export_nickel(source)
        self.assertEqual(index["order"], [REUSE, VOLUME])
        self.assertEqual(index["by-id"][REUSE]["expectation"], "excluded")
        volume = index["by-id"][VOLUME]
        self.assertNotIn("expectation", volume)
        self.assertEqual(volume["practises"][0]["guidance"], "unknown")
        self.assertEqual(volume["checks"], [])

    def test_knowledge_page_follows_decisions_only(self):
        with TemporaryDirectory() as directory:
            def trial(name, activity, action):
                source = Path(directory) / f"{name}.ncl"
                source.write_text(f'''(import "{CURRICULUM}/knowledge-index.ncl")
                    ((import "{HELPERS}/fixtures/knowledge.ncl") @
                     [{{ item = "{KEY}", expectation = ["{action}"], proposed = true }}])
                    [{{ id = "PLAN-01", spec.lecture.activities = [
                        {{ id = "trial", teaching."{activity}" = "practise" }}
                    ] }}]''')
                return export_nickel(source)

            original = trial("original", KEY, "apply")
            moved = trial("moved", RULE, "apply")
            revised = trial("revised", RULE, "recall")
        self.assertNotEqual(original["order"], moved["order"])
        page = knowledge_page(original)
        self.assertEqual(page, knowledge_page(moved))
        self.assertIn("#composite-key) | Proposed | — | — | — | ✓ |", page)
        self.assertIn("#named-volume) | Adopted | ✓ | — | ✓ | — |", page)
        self.assertIn("#bind-mount) | Excluded |", page)
        self.assertIn("#restart-preserves-writable-layer) | Pending |", page)
        self.assertIn("#latest-accepted-update) | Omitted |", page)
        self.assertEqual(knowledge_page(revised), page.replace(
            "Proposed | — | — | — | ✓ |", "Proposed | — | ✓ | — | — |"))

    def test_storage_example(self):
        entries = export_nickel(HELPERS / "fixtures/knowledge.ncl")
        self.assertEqual({e["item"]: e["expectation"] for e in entries}, {
            VOLUME: ["recognize", "explain"],
            REUSE: ["explain"],
            "CONCEPT@TOPIC:containers/storage//bind-mount": "excluded",
            "PRIN@TOPIC:containers/storage//restart-preserves-writable-layer": "pending",
        })

    def test_decision_contract(self):
        with TemporaryDirectory() as directory:
            source = Path(directory) / "knowledge.ncl"

            def validate(*rows):
                source.write_text(f'let r = import "{HELPERS.parent}/registry.ncl" in [' + ", ".join(
                    f'{{ item = {item}, expectation = {json.dumps(value)} }}'
                    for item, value in rows
                ) + "]")
                return export_nickel(source, CURRICULUM / "knowledge-contract.ncl")

            volume = "r.concepts.named-volume"
            reuse = "r.principles.replacement-reuses-mounted-data"
            self.assertEqual(validate(), [])
            validate((volume, ["recall"]), (reuse, ["apply", "explain"]))
            target = (volume, ["apply"])
            for rows in [
                [(f'std.record.update "id" "{VOLUME}-missing" {volume}', ["apply"])],
                [(json.dumps(VOLUME), ["apply"])],
                [("r.competencies.diagnose-discrepancy", "excluded")],
                [("r.tools.git", "pending")],
                [(reuse, [])],
                [(reuse, ["procedure"])],
                [(volume, ["apply", "excluded"])],
                [(volume, ["apply", "explain", "apply"])],
                [target, target],
                [target, (reuse, "pending"), (volume, "excluded")],
                [target, (volume + " & { alias = true }", ["explain"])],
            ]:
                with self.subTest(rows=rows), self.assertRaises(ValueError):
                    validate(*rows)


class KnowledgeDemandTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.registry = load_registry(HELPERS.parent)
        fixture = export_nickel(HELPERS / "fixtures/knowledge-demands.ncl")
        cls.activity = fixture["activity"]
        cls.checks = fixture["checkpoint"]["checks"]

    def test_mixed_roles_and_partial_checks(self):
        validate_activity(self.activity, True, "ACT@PLAN-03//compare-mounts")
        for check in self.checks:
            prepare_check(check, self.registry)
        plan = dict(id="PLAN-03", week=3, lecture=dict(activities=[self.activity]),
                    checks=self.checks)
        course = analyze({3: plan})
        restart = self.registry["principles"]["restart-preserves-writable-layer"]
        basic = self.checks[1]["operations"][0]["assesses"]["levels"][-1]
        self.assertIn(basic, self.registry["levels"])
        self.assertEqual(self.checks[0]["operations"][0]["assesses"]["knowledge"]["apply"], [REUSE])
        self.assertEqual([(e.item, e.role, e.actions) for e in course.events], [
            (restart, "assume", ("recall",)),
            (VOLUME, "introduce", ()),
            (REUSE, "practise", ("explain", "apply")),
            (basic, "practise", ()),
            (REUSE, "check", ("apply",)),
            (VOLUME, "check", ("recognize",)),
            (REUSE, "check", ("explain",)),
            (basic, "check", ()),
        ])
        _, _, practice, _, prediction, recognition, _, _ = course.events
        self.assertFalse(any(e.item.startswith("TOOL@") for e in course.events))
        self.assertEqual(recognition.performance, "unknown")
        self.assertEqual(practice.support, self.activity["support"])
        self.assertIsNone(prediction.changed_case)
        for event in (practice, prediction):
            self.assertEqual(event.guidance, "guided")
            self.assertEqual(event.performance, "unknown")
        self.assertIn("knowledge explain, apply", describe(practice))
        self.assertIn("changed case", describe(practice))

    def test_lab_and_checkpoint(self):
        ref = "EX@LAB-03//EX-01"
        step = dict(self.activity, exercise=ref, id=activity_ref(ref, self.activity["id"]))
        del step["support"]
        index_activities(ref, [step], self.registry, {})
        plan = dict(id="PLAN-03", week=3, activities=[step], exercises={ref: {}},
                    checks=[dict(self.checks[0], checkpoint=ref)])
        course = analyze({3: plan})
        practice, check = [e for e in course.events if e.item == REUSE]
        demand, = [d for d in course.demands if d.path[0] is check]
        self.assertEqual(demand.earlier, [practice])
        self.assertEqual(practice.at["location"], "lab")
        self.assertEqual(practice.actions, ("explain", "apply"))
        self.assertEqual(check.actions, ("apply",))

    def test_knowledge_maps_are_rejected(self):
        op = self.activity["operations"][1]
        for item in (self.registry["tools"]["docker"], self.checks[1]["operations"][0]["assesses"]["levels"][-1],
                     self.registry["concepts"]["bind-mount"]):
            with self.subTest(item=item), self.assertRaisesRegex(ValueError, "Invalid operation"):
                validate_operation(dict(op, knowledge={item: ["apply"]}), "student", "predict")
        with self.assertRaisesRegex(ValueError, "knowledge"):
            prepare_check(dict(self.checks[0], knowledge={VOLUME: ["apply"]}), self.registry)

    def test_invalid_actions_in_nickel(self):
        with TemporaryDirectory() as directory:
            source = Path(directory) / "check.ncl"
            for actions in (["apply"], [], ["apply", "apply"], ["procedure"], ["changed-case"], ["unknown"]):
                source.write_text(f'''let c = import "{HELPERS.parent}/contracts.ncl" in
                    let r = import "{HELPERS.parent}/registry.ncl" in
                    {{ id = "test", action = "Explain.", result = "Explained.", role = "guided",
                       requires = {{}}, practises = {{ principles = [r.principles.replacement-reuses-mounted-data] }},
                       knowledge = [{{ item = r.principles.replacement-reuses-mounted-data,
                                       actions = {json.dumps(actions)} }}] }} | c.operation''')
                with self.subTest(actions=actions), self.assertRaises(ValueError):
                    export_nickel(source)


def test_shared_schedule_queries():
    plan = relationship_plan()
    _, gap = plan["quiz-questions"]
    checkpoint, = plan["checks"]
    plan["reviewed-items"] = [VOLUME]
    plan["inputs"] = {"assumed": {"knowledge": {"recall": [KEY]}}}
    plan["practice-evidence"] = [
        dict(item={"unresolved": "unclassified"}, role="practise", evidence="authored",
             timing="unknown", source="fixture", scope_id="decision", scope="select a row"),
    ]
    # The same item may be listed under two topics. Neither adds teaching time.
    course = CourseEvidence({7: plan})
    course.members = {"first": [RULE], "second": [RULE]}
    assert course.coverage(plan, VOLUME, "practice") == "gap"
    assert course.coverage(plan, REUSE, "practice") == "unknown"
    assert course.coverage(plan, RULE, "practice") == "mapped"
    assert course.teaching_minutes(plan) == 10
    with closing(sqlite3.connect(":memory:")) as db:
        db.row_factory = sqlite3.Row
        course.index_schedule(db)
        assert db.execute("SELECT count(*) FROM membership WHERE item=?", (RULE,)).fetchone()[0] == 2
        assert db.execute("SELECT sum(minutes) FROM activity").fetchone()[0] == 10
        assert db.execute("SELECT count(*) FROM prompt").fetchone()[0] == 3
        assert db.execute("SELECT review_gap FROM operation WHERE owner=?", (gap["id"],)).fetchone()[0]
        assert json.loads(db.execute("SELECT assumptions FROM plan").fetchone()[0]) == plan["inputs"]["assumed"]
        rows = list(export_events(db))
    assert len(rows) == len(course.preparation.events)
    assert all(r["operation_order"] for r in rows if r["operation"])
    assert {r["actor"] for r in rows if r["role"] == "introduce"} == {"staff"}
    assert {r["item"] for r in rows if r["anchor"] == checkpoint["id"] and r["role"] == "check"} == {
        KEY, RULE, "LVL@CMP:inspect-stored-state//compare-rows/basic"}
    assert not any(r["role"] == "check" and r["anchor"] == gap["id"] for r in rows)
    unresolved, = [r for r in rows if r["unresolved"]]
    assert unresolved["position"] is None and unresolved["evidence"] == "authored"
    assert (unresolved["source"], unresolved["scope_id"], unresolved["scope"]) == (
        "fixture", "decision", "select a row")
    assert all(e.evidence == "planned" for e in course.scheduled.events)


def test_schedule_edit_reaches_markdown_and_export():
    plan = relationship_plan()
    step = plan["lecture"]["activities"][1]
    for guidance in ("guided", "independent"):
        step["operations"][0]["role"] = guidance
        snapshot = CourseEvidence({7: plan})
        with closing(sqlite3.connect(":memory:")) as db:
            db.row_factory = sqlite3.Row
            snapshot.index_schedule(db)
            practice, = [r for r in export_events(db) if r["item"] == RULE and r["role"] == "practise"]
        assert practice["guidance"] == guidance
        assert practice["actions"] == ["explain", "apply"]
        assert practice["actor"] == "student" and practice["changed_case"]
        line, = [line for line in occurrences(snapshot.scheduled, set())
                 if practice["operation"] in line and "explain, apply" in line]
        assert f"{guidance} · Marked rows." in line

    del step["minutes"]
    snapshot = CourseEvidence({7: plan})
    assert snapshot.teaching_minutes(plan) == 7
    with closing(sqlite3.connect(":memory:")) as db:
        snapshot.index_schedule(db)
        assert db.execute("SELECT count(*) FROM activity WHERE minutes IS NULL").fetchone()[0] == 1
