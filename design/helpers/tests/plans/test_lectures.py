"""Check lecture ownership, slide coverage and timing."""
import json
from pathlib import Path
from unittest.mock import patch

from competency_model import load_competencies, model
from render.render_scope import views
from render.render_tools import coverage, inventory
from simulate_workload import schedule
from plans import check_sources, export_nickel, load_plans, validate

from .support import PlanTestCase, unchanged_plans


class LectureTests(PlanTestCase):
    def test_session_slides_match_teaching_sequence(self):
        lectures = self.root.parents[1] / "lectures"
        expected = json.loads(Path(__file__).with_name("lecture_slides.json").read_text())
        sessions = sorted(lectures.glob("lecture-*/session.ncl"))
        self.assertCountEqual([path.parent.name for path in sessions], expected)
        probe = self.root / "slides.ncl"
        for path in sessions:
            name = path.parent.name
            with self.subTest(lecture=name):
                session = export_nickel(path)
                slides = [slide | {"entity-type": "Slide"} for slide in expected[name]]
                self.assertEqual(session["slides"], slides)
                self.assertNotIn("slide-order", session)
                self.assertNotIn("slide-by-id", session)
                if name != "lecture-07":
                    probe.write_text(f'(import "../../lectures/{name}/session.ncl").slide-by-id')
                    self.assertEqual(export_nickel(probe), {s["id"]: s for s in session["slides"]})

    def test_teaching_records_survive_validation_until_export(self):
        probe = self.root / "teaching.ncl"
        probe.write_text("""
            let session = import "../../lectures/lecture-08/session.ncl" in
            let pilot = import "../../lectures/lecture-07/session.ncl" in
            let first = std.array.at 0 in
            let link = first session.slide-by-id.wrong-split.teaching in
            let activity = first pilot.activities.keys.teaching in
            {
              introduction = (first session.introduce).title,
              mentioned = (first session.mentioned-tools).title,
              demonstrated = (first session.demonstrated-tools).key,
              slide = [link.item.title, link.role],
              step = [activity.item.title, activity.role],
              summary = session,
            }
        """)
        data = export_nickel(probe)
        self.assertEqual(data["introduction"], "Test oracle")
        self.assertEqual(data["mentioned"], "GitHub Actions")
        self.assertEqual(data["demonstrated"], "pytest")
        self.assertEqual(data["slide"], ["Test oracle", "introduce"])
        self.assertEqual(data["step"], ["Composite key", "introduce"])
        session = data["summary"]
        self.assertEqual(session["slides"][0]["teaching"], {session["introduce"][0]: "introduce"})
        self.assertEqual(session["mentioned-tools"], ["TOOL@TOPIC:integration//github-actions"])
        self.assertEqual(session["demonstrated-tools"], ["TOOL@TOPIC:testing//pytest"])

    def test_invalid_lecture_relationships(self):
        probe = self.root / "invalid-links.ncl"
        probe.write_text("""
            let r = import "../registry.ncl" in
            { teaching = [{ item = r.concepts.test-oracle, role = "guided" }] } | (import "session.ncl")
        """)
        self.assertEqual(export_nickel(probe)["teaching"], {"CONCEPT@TOPIC:testing//test-oracle": "guided"})
        for field in [
            'introduce = [r.tools.git]',
            'mentioned-tools = [r.concepts.test-oracle]',
            'demonstrated-tools = [r.tools.git, r.tools.git]',
            'teaching = [{ item = r.concepts.test-oracle, role = "graded" }]',
            'teaching = [{ item = r.tools.git, role = "introduce" }]',
            'teaching = [link, link]',
            'teaching = [link, { item = r.concepts.test-oracle, role = "independent" }]',
            'slides = [{ id = "demo", teaching = [link, link] }]',
        ]:
            with self.subTest(field=field):
                probe.write_text(f"""
                    let r = import "../registry.ncl" in
                    let link = {{ item = r.concepts.test-oracle, role = "guided" }} in
                    {{ {field} }} | (import "session.ncl")
                """)
                with self.assertRaises(ValueError):
                    export_nickel(probe)

    def test_slide_order_requires_each_key_once(self):
        source = (self.root.parents[1] / "lectures/lecture-02/session.ncl").read_text()
        probe = self.root / "session.ncl"
        first = '"opening-incident",'
        self.assertIn(first, source)
        for case, replacement in [("duplicate", first + first), ("missing", ""),
                                  ("unknown", first + '"unknown",')]:
            with self.subTest(case=case):
                probe.write_text(source.replace(first, replacement, 1))
                with self.assertRaises(ValueError):
                    export_nickel(probe)

    def test_lecture_ownership_and_defense(self):
        plans = unchanged_plans()
        for plan in plans.values():
            week = plan["week"]
            if week == 11:
                source = self.records / plan["id"] / "plan.ncl"
                defense = "labs/lab-10/lab/defense.ncl"
                self.assertIn(f'import "../../../../{defense}"', source.read_text())
                self.assertEqual(export_nickel(source)["lab"], export_nickel(self.root.parents[1] / defense))
                self.assertNotIn("lecture", plan)
                self.assertEqual(plan["lab"]["minutes"], 180)
                continue
            path = f"lectures/lecture-{week:02}/session.ncl"
            self.assertIn(path, (self.records / plan["id"] / "plan.ncl").read_text())
            source = self.records / plan["id"] / "plan.ncl"
            lab = f"labs/lab-{week:02}/lab/lab.ncl"
            self.assertEqual(source.read_text().count(f'import "../../../../{lab}"'), 1)
            self.assertNotIn("/exercise.ncl", source.read_text())
            composed = export_nickel(source)["lab"]
            self.assertEqual(composed["routine"], 2 <= week <= 9)
            self.assertNotIn("routine-minutes", composed)
            self.assertEqual(composed, export_nickel(self.root.parents[1] / lab))
            session = export_nickel(self.root.parents[1] / path)
            self.assertEqual("activities" in session, week in (1, 2, 3, 7))
            for step in session.get("activities", []):
                self.assertTrue(step["operations"])
                self.assertNotIn("outcomes", step)

    def test_lecture_requires_an_order_and_closed_activities(self):
        source = self.root.parents[1] / "lectures/lecture-02/session.ncl"
        target = self.root / "invalid-session.ncl"
        text = source.read_text()
        for old, new in [
            ('activities-order =', 'unused ='),
            ('opening-incident = {\n      minutes', 'opening-incident = { unexpected = true,\n      minutes'),
            ('minutes = 10,', ''),
            ('minutes = 10,', 'minutes = false,'),
            ('actor = "staff",', ''),
        ]:
            with self.subTest(old=old, new=new):
                self.assertIn(old, text)
                target.write_text(text.replace(old, new, 1))
                with self.assertRaises(ValueError):
                    export_nickel(target)

    def test_public_session_and_missing_private_schedule(self):
        labs = self.root.parents[1] / "labs"
        labs.unlink()  # Remove only the temporary symlink.
        with self.assertRaisesRegex(ValueError, "Missing labs checkout"):
            check_sources(self.root)
        labs.mkdir()
        with self.assertRaisesRegex(ValueError, "Missing labs checkout"):
            load_plans(self.root)
        (labs / "lab-01").mkdir()
        with self.assertRaisesRegex(ValueError, "lab-01/lab/lab.ncl"):
            check_sources(self.root)

    def test_lecture_tool_summary_excludes_practice_and_rejects_operation_tools(self):
        lecture = self.root.parents[1] / "lectures/lecture-07"
        source = self.root / "session.ncl"
        for name in ("coverage.ncl", "lecture.ncl"):
            (self.root / name).symlink_to(lecture / name)
        # Keep the lecture's relative imports intact when evaluating a modified session.
        text = (lecture / "session.ncl").read_text()
        source.write_text(text.replace("mark-affected-row = {", "mark-affected-row = { tools = [],", 1))
        with self.assertRaises(ValueError):
            export_nickel(source)
        source.write_text(text)
        session = export_nickel(source)
        self.assertEqual(session["demonstrated-tools"], ["TOOL@TOPIC:database//pgadmin"])

    def test_lecture_slide_coverage(self):
        lecture = unchanged_plans()["count"]["lecture"]
        session = export_nickel(self.root.parents[1] / "lectures/lecture-07/session.ncl")
        steps = lecture["activities"]
        self.assertEqual(steps, session["activities"])
        self.assertEqual(sum(step["minutes"] for step in steps), session["minutes"])
        self.assertEqual([step["stage"] for step in steps], [
            "Bridge · Objective · Pre-assessment · Participatory", "Explain", "Derive",
            "Demonstrate", "Compare", "Participatory · Post-assessment · Summary"])
        self.assertEqual([slide["boppps"] for slide in session["slides"]],
                         ["Bridge", "Objective", "Pre-assessment"]
                         + ["Participatory"] * 17
                         + ["Post-assessment", "Summary"])
        self.assertEqual(lecture["demonstrated-tools"], ["TOOL@TOPIC:database//pgadmin"])
        for step in steps:
            entries = step["coverage"]
            for field in ("teaching",):
                self.assertEqual(step[field], {key: value for entry in entries
                                               for key, value in entry[field].items()})
            for entry in entries:
                self.assertTrue(all(entry[key] for key in ("subject", "method", "level", "slide-id")))
        self.assertEqual([e["slide-id"] for e in steps[3]["coverage"]], ["filter", "join", "refresh"])
        self.assertEqual([op["role"] for op in steps[3]["operations"]], ["introduce"] * 3)
        self.assertEqual(steps[3]["operations"][0]["requires"]["knowledge"]["apply"], ["CONCEPT@TOPIC:database//composite-key"])
        self.assertIn("tradeoff", steps[4]["coverage"][-1])
        self.assertEqual(steps[-1]["teaching"]["CONCEPT@TOPIC:testing//test-oracle"], "guided")

    def lecture_plan(self):
        plans = unchanged_plans()
        plans["count"]["lecture"]["activities"] = [
            {
                "id": "model",
                "software-need": "Project the database.",
                "actor": "staff",
                "minutes": 50,
                "task": "Show the stored choices.",
                "support": "Project the query.",
                "teaching": {"CONCEPT@TOPIC:database//composite-key": "introduce"},
                "operations": [dict(id="query-stored-choices", action="Query.", result="Rows.", role="introduce", requires={},
                                    introduces=dict(levels=["LVL@CMP:inspect-stored-state//query-pgadmin/basic"]))],
                "supplied": ["Poll ID"],
            },
            {
                "id": "forecast",
                "no-software": "Paper prediction.",
                "actor": "student",
                "minutes": 40,
                "task": "Predict the next count.",
                "support": "Leave the rows visible.",
                "requires": ["model"],
                "teaching": {"CONCEPT@TOPIC:containers/storage//container-writable-layer": "guided", "PRIN@TOPIC:containers/storage//restart-preserves-writable-layer": "independent"},
                "operations": [dict(id="predict-next-count", action="Predict.", result="One vote per voter.", role="guided", requires={},
                                    practises={})],
                "decisions": ["Which rows count?"],
                "supplied": [],
                "results": ["One vote per voter."],
            },
        ]
        validate(plans)
        return plans

    def test_lecture_guide_and_lab_clock(self):
        plans = self.lecture_plan()
        plan = plans["count"]
        with patch.dict(plan["activities"][0], {"requires": ["forecast"]}):
            with self.assertRaisesRegex(ValueError, "local prerequisites"):
                validate(plans)
        pages = views(plans, self.root)
        page = pages[self.records / "PLAN-07/evidence.md"]
        guide = pages[self.records / "PLAN-07/activities.md"].split("## Activity schedule")[1]
        self.assertIn("The 180-minute lab includes 100 minutes for the 4 exercises "
                      "and 80 minutes for the shared routine.", guide)
        self.assertLess(guide.index("· model —"), guide.index("· forecast —"))
        self.assertLess(guide.index("· forecast —"), guide.index("· ACT@LAB-07//EX-02//inspect —"))
        self.assertIn("**Staff demonstration** · model", guide)
        self.assertIn("**Student practice** · forecast", guide)
        self.assertIn("**Supplied choices** · None", guide)
        self.assertIn("**Supplied choices** · Poll ID", guide)
        self.assertEqual(guide.split("### ", 2)[1].count("**Student decisions**"), 1)
        self.assertIn("Which rows count?", guide)
        self.assertIn("One vote per voter.", guide)
        self.assertIn("OP@PLAN-07//ACT:forecast//predict-next-count · Predict. One vote per voter.", page)
        self.assertIn("| model | Exposure |", page)
        self.assertIn("TOOL@TOPIC:database//pgadmin", next(r for r in page.splitlines() if r.startswith("| model | OP@PLAN-07//ACT:model//")))
        self.assertIn("TOOL@TOPIC:database//psql", next(r for r in page.splitlines() if r.startswith("| ACT@LAB-07//EX-02//inspect | OP@LAB-07//EX-02//ACT:inspect//predict-switch-counts")))
        self.assertIn("PLAN-07/README.md) · 190 min", pages[self.root.parent / "views/schedule.md"])
        self.assertEqual(schedule(plan, 5, 10), schedule(load_plans()["count"], 5, 10))
        db = model(plans, plan, load_competencies())
        self.addCleanup(db.close)
        self.assertEqual(db.execute("SELECT sum(minutes) FROM item WHERE week=7").fetchone()[0], 100)
        uses, _ = coverage(plan, load_competencies()["pilot"], inventory())
        self.assertEqual([(u.category, u.source) for u in uses if u.tool == "TOOL@TOPIC:database//pgadmin"],
                         [("Demonstrated", "lecture"), ("Demonstrated", "model")])

    def test_empty_and_omitted_lecture(self):
        plans = unchanged_plans()
        page = self.records / "PLAN-03/activities.md"
        plans["persistence"]["lecture"].pop("activities", None)
        plans["persistence"]["activities"][0].pop("requires", None)
        self.assertNotIn("No individual lecture activities", views(plans, self.root)[page])
        plans["persistence"]["lecture"]["activities"] = []
        self.assertIn("No individual lecture activities", views(plans, self.root)[page])

    def test_invalid_lecture(self):
        plans = self.lecture_plan()
        staff, student = plans["count"]["lecture"]["activities"]
        for step, changes, error in [
            (staff, {"id": "ACT@LAB-07//EX-02//inspect"}, "duplicate ID"),
            (staff, {"actor": None}, "actor"),
            (staff, {"support": " "}, "support"),
            (staff, {"teaching": {"CONCEPT@TOPIC:database//composite-key": "guided"}}, "teaching role"),
            (staff, {"decisions": ["Choose"]}, "Student decisions"),
            (staff, {"requires": ["forecast"]}, "earlier activities"),
            (student, {"exercise": "EX@LAB-07//EX-99"}, "Unscheduled exercise"),
            (student, {"minutes": 39}, "lecture budget"),
            (student, {"results": [" "]}, "results"),
            (student, {"id": "old_key"}, "activity key"),
            (student, {"id": "ACT@PLAN-07//bad--key"}, "activity key"),
            (student, {"no-operation": ""}, "operation mapping"),
            (student, {"operations": [dict(student["operations"][0], id="OP@PLAN-07//ACT:bad-//run")]}, "Invalid operation"),
            (student, {"operations": [dict(student["operations"][0], id="OP@PLAN-03//ACT:forecast//predict-next-count")]}, "expected OP@PLAN-07"),
            (student, {"no_operation": ""}, "operation mapping"),
            (staff, {"no_operation": "Reasoning"}, "operation mapping"),
            (staff, {"operations": [dict(staff["operations"][0], role="guided")]}, "operation role"),
            (staff, {"operations": [dict(staff["operations"][0], result="")]}, "Invalid operation"),
            (staff, {"operations": [dict(staff["operations"][0], requires=dict(levels=["CMP:missing"]))]}, "Invalid levels"),
            (staff, {"operations": [dict(staff["operations"][0], requires=staff["operations"][0]["introduces"])]}, "conflicting"),
        ]:
            with self.subTest(changes=changes), patch.dict(step, changes):
                with self.assertRaisesRegex(ValueError, error):
                    validate(plans)
