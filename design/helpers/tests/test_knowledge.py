"""Validate SET knowledge decisions and their independent use in weekly plans."""

import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from course_coverage import analyze, scheduled_events
from labs import index_activities
from plans import HELPERS, activity_ref, export_nickel, load_registry, prepare_check, validate_activity, validate_operation
from render.render_coverage import describe


CURRICULUM = HELPERS.parent / "curriculum"
VOLUME = "CONCEPT@TOPIC:containers/storage//named-volume"
REUSE = "PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data"


class KnowledgeTests(unittest.TestCase):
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
        roles = {"requires": "assume", "introduces": "introduce", "practises": "practise", "checks": "check"}
        for key, entry in (entries | index["levels"]).items():
            for field, role in roles.items():
                with self.subTest(key=key, field=field):
                    self.assertEqual(
                        [(u["plan"], u["source"], u.get("operation"), u["actions"],
                          u["guidance"], u.get("changed-case")) for u in entry[field]],
                        [(e.at["plan"], e.source, e.at.get("operation"), list(e.actions),
                          e.guidance, e.changed_case) for e in events if e.item == key and e.role == role],
                    )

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
                source.write_text("[" + ", ".join(
                    f'{{ item = "{item}", expectation = {json.dumps(value)} }}'
                    for item, value in rows
                ) + "]")
                return export_nickel(source, CURRICULUM / "knowledge-contract.ncl")

            self.assertEqual(validate(), [])
            validate((VOLUME, ["recall"]), (REUSE, ["apply", "explain"]))
            target = (VOLUME, ["apply"])
            for rows in [
                [(VOLUME + "-missing", ["apply"])],
                [("CMP:diagnose-discrepancy", "excluded")],
                [("TOOL@TOPIC:containers/storage//docker", "pending")],
                [(REUSE, [])],
                [(REUSE, ["procedure"])],
                [(VOLUME, ["apply", "excluded"])],
                [(VOLUME, ["apply", "explain", "apply"])],
                [target, target],
                [target, (REUSE, "pending"), (VOLUME, "excluded")],
                [target, (VOLUME, ["explain"])],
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
        docker = self.registry["tools"]["docker"]
        basic = self.checks[1]["operations"][0]["assesses"][-1]
        self.assertIn(basic, self.registry["levels"])
        self.assertEqual(self.checks[0]["operations"][0]["assesses"], [REUSE])
        self.assertEqual([(e.item, e.role, e.actions) for e in course.events], [
            (docker, "mention", ()),
            (restart, "assume", ()),
            (VOLUME, "introduce", ()),
            (REUSE, "practise", ("apply", "explain")),
            (basic, "practise", ()),
            (REUSE, "check", ("apply",)),
            (VOLUME, "check", ("recognize",)),
            (REUSE, "check", ("explain",)),
            (basic, "check", ()),
        ])
        supplied, _, _, practice, _, prediction, recognition, _, _ = course.events
        self.assertIsNone(supplied.changed_case)
        self.assertEqual(supplied.support, "Copy the supplied command verbatim.")
        self.assertEqual(recognition.performance, "unknown")
        self.assertEqual(practice.support, self.activity["support"])
        self.assertIsNone(prediction.changed_case)
        for event in (practice, prediction):
            self.assertEqual(event.guidance, "guided")
            self.assertEqual(event.performance, "unknown")
        self.assertIn("knowledge apply, explain", describe(practice))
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
        self.assertEqual(practice.actions, ("apply", "explain"))
        self.assertEqual(check.actions, ("apply",))

    def test_knowledge_maps_are_rejected(self):
        op = self.activity["operations"][1]
        for item in (self.registry["tools"]["docker"], self.checks[1]["operations"][0]["assesses"][-1],
                     self.registry["concepts"]["bind-mount"]):
            with self.subTest(item=item), self.assertRaisesRegex(ValueError, "knowledge"):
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
                if actions == ["apply"]:
                    export_nickel(source)
                else:
                    with self.subTest(actions=actions), self.assertRaises(ValueError):
                        export_nickel(source)
