"""Check the course-only migration path and the optional pinned lab checkout."""
from contextlib import redirect_stderr
from io import StringIO
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from exercises import catalogue
from plans import check_sources, load_plans
from render_briefs import exercise_requirements, generate, render
from render_competencies import load_competencies, model
from render_exercises import generate as generate_exercises
from render_readiness import build_status, evidence, input_revision, specification_gaps
from render_scope import views
from render_tools import render as tool_review
from simulate_workload import schedule


PLAN = """{
  title = "Pilot",
  problem = "Which input would distinguish the repairs?",
  candidates = ["EX-999"],
  lab = {
    routine = true,
    minutes = 180,
    tasks = [
      [20, "Prepare?"],
      [80, "Compare?"],
    ],
  },
  activities = [
    {
      id = "prepare",
      investigation = 1,
      minutes = 20,
      outcomes = ["W1-01"],
      task = "Predict.",
      support = "Give the rule.",
      operations = [{action = "Predict.", result = "A count.", role = "guided", tools = []}],
      no_software = "On paper.",
    },
    {
      exercise = "EX-900",
      minutes = 80,
      investigation = 2,
      requires = ["prepare"],
    },
  ],
  checks = [
    {
      id = "prediction",
      checkpoint = "prepare",
      outcomes = ["W1-01"],
      kind = "Sample",
      evidence = "Prediction",
      limit = "On paper",
      no_software = "Read the prediction.",
    },
    {
      id = "verdict",
      checkpoint = "EX-900/judge",
      outcomes = ["W1-01"],
      kind = "Sample",
      evidence = "Counts",
      limit = "One input",
      software_need = "Supply two independent replay inputs.",
    },
  ],
}
"""

EX = """{
  title = "Compare",
  lab = "lab-01",
  implementation = "draft",
  capabilities = {
    replay = "Run each candidate on a fresh pair.",
  },
  outcomes = [
    {
      id = "W1-01",
      level = "Evaluate",
      requires = [],
      action = "Compare.",
      criterion = "Use counts.",
      limit = "One poll.",
      targets = ["CMP-004"],
      rationale = "A worked case supplies the choice.",
    },
  ],
  activities = [
    {
      id = "run",
      minutes = 50,
      task = "Run the two candidates.",
      support = "Show the runner.",
      outcomes = ["W1-01"],
      operations = [{action = "Run both.", result = "Two counts.", role = "guided", tools = ["TOOL-024"]}],
    },
    {
      id = "judge",
      minutes = 30,
      requires = ["run"],
      task = "Give each verdict.",
      support = "Ask about totals.",
      outcomes = ["W1-01"],
      operations = [{action = "Compare counts.", result = "A verdict.", role = "guided", tools = []}],
    },
  ],
}
"""


class ExerciseTests(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.course = Path(folder.name)
        self.design = self.course / "design"
        self.plans = self.design / "plans"
        self.source = self.plans / "plan/PLAN-001/plan.ncl"
        self.exercise = self.design / "exercises/ex/EX-900.ncl"
        for path, text in ((self.source, PLAN), (self.exercise, EX)):
            path.parent.mkdir(parents=True)
            path.write_text(text)
        self.exercise.with_name("EX-999.ncl").write_text(EX.replace("EX-900", "EX-999"))

    def plan(self):
        return load_plans(self.plans)["PLAN-001"]

    def test_catalogue_metadata(self):
        command = [sys.executable, "-B", Path(__file__).with_name("exercises.py")]
        records = json.loads(subprocess.check_output(command))
        persistence = records["EX-001"]
        self.assertEqual(persistence["concepts"], ["CONCEPT-001", "CONCEPT-002"])
        self.assertEqual(persistence["principles"], ["PRIN-001", "PRIN-002"])
        self.assertEqual(persistence["activities"][1]["operations"][0]["role"], "assume")
        self.assertEqual(persistence["competencies"], ["CMP-003", "CMP-012"])
        self.assertNotIn("operations", records["EX-003"])
        self.assertEqual(records["EX-003"]["activities"], [])
        for record in records.values():
            self.assertNotIn("CAP-", json.dumps(record))
        compare = records["EX-014"]
        self.assertEqual(compare["tools"], ["TOOL-002", "TOOL-024"])
        self.assertEqual(compare["competencies"], ["CMP-004", "CMP-005", "CMP-006"])
        self.assertEqual(compare["activities"][-1]["competencies"], ["CMP-006"])

    def test_external_outcomes_and_tools(self):
        self.exercise.write_text(EX.replace('outcomes = ["W1-01"]', 'outcomes = ["W1-02"]'))
        record = catalogue(self.design)["EX-900"]
        self.assertEqual(record["external_outcomes"], ["W1-02"])
        self.assertEqual(record["activities"][0]["competencies"], [])
        self.assertEqual(record["tools"], ["TOOL-024"])

    def test_proposal_contract(self):
        source = """{
          title = "Propose",
          teaching = { CONCEPT-002 = "assume" },
          sections = [{heading = "Goal", text = "Compare."}],
        }"""
        self.exercise.write_text(source)
        self.assertEqual(catalogue(self.design)["EX-900"]["concepts"], ["CONCEPT-002"])
        for old, new in (("assume", "unknown"), ("CONCEPT-002", "OP-002"),
                         ("teaching", "roles"), ("Compare.", " ")):
            with self.subTest(new=new), self.assertRaisesRegex(ValueError, "EX-900.ncl"):
                self.exercise.write_text(source.replace(old, new))
                catalogue(self.design)

    def test_invalid_metadata(self):
        for old, new in (
            ("targets =", "target ="), ("CMP-004", "OP-004"), ("CMP-004", "CMP-999"),
            ("guided", "unknown"), ("TOOL-024", "TOOL-999"), ("minutes = 50", "minutes = 0"),
            ('requires = ["run"]', 'requires = ["judge"]'),
        ):
            with self.subTest(new=new), self.assertRaises(ValueError):
                self.exercise.write_text(EX.replace(old, new))
                catalogue(self.design)

    def test_generated_exercises(self):
        guide = self.design / "exercises/README.md"
        guide.write_text("Guide\n<!-- Exercises -->\n<!-- End exercises -->\n")
        page = self.exercise.with_suffix(".md")
        generate_exercises(self.design)
        generate_exercises(self.design, check=True)
        self.assertIn("[EX-900 · Compare](ex/EX-900.md)", guide.read_text())
        self.assertIn("### run · 50 min", page.read_text())
        self.assertIn("Run each candidate on a fresh pair.", page.read_text())
        self.assertIn("Tools — None", page.read_text())
        self.exercise.write_text(EX.replace(', tools = []', ''))
        generate_exercises(self.design)
        self.assertIn("Tools — Unknown", page.read_text())
        self.assertNotIn("Tools — None", page.read_text())
        for path in (page, guide):
            with self.subTest(path=path):
                path.write_text(path.read_text().replace("Compare", "Stale"))
                with self.assertRaisesRegex(ValueError, "Stale"):
                    generate_exercises(self.design, check=True)
                generate_exercises(self.design)
        self.exercise.unlink()
        with self.assertRaisesRegex(ValueError, "Missing exercise sources"):
            generate_exercises(self.design, check=True)

    def test_shared_schedule(self):
        plans = load_plans(self.plans)
        plan = plans["PLAN-001"]
        self.assertEqual([a["id"] for a in plan["activities"]], ["prepare", "EX-900/run", "EX-900/judge"])
        self.assertEqual([a.get("requires") for a in plan["activities"]], [None, ["prepare"], ["EX-900/run"]])
        self.assertEqual(schedule(plan, 5, 10)["last"], 135)
        guide = views(plans, self.plans)[self.source.with_name("README.md")]
        self.assertIn("EX-900/judge", guide)
        self.assertNotIn("SV-", guide)
        generate(self.design)
        generate(self.design, check=True)
        brief = self.source.with_name("brief.md").read_text()
        self.assertNotIn("EX-999", guide + brief)
        self.assertEqual(brief.count("Run each candidate on a fresh pair."), 1)
        self.assertIn("Supply two independent", brief)
        self.assertIn("Draft exercise", brief)
        self.assertIn("unverified", brief)
        requirements = exercise_requirements(plan)
        self.assertEqual(list(requirements), ["EX-900"])
        self.assertEqual(build_status(plan), "unavailable")
        self.assertIn("EX-900 lacks a lab implementation.", specification_gaps(plan))
        self.assertEqual(evidence(plan, requirements, "x", {})[:2], ("Unknown", "Unknown"))
        revision = input_revision(plan, {}, {}, self.design)
        self.exercise.with_name("EX-999.ncl").write_text("Different proposal")
        self.assertEqual(revision, input_revision(plan, {}, {}, self.design))
        self.exercise.write_text(EX.replace("fresh pair", "new input"))
        self.assertNotEqual(revision, input_revision(plan, {}, {}, self.design))
        profiles = {"prediction": ["Proposed", "Sample"], "verdict": ["Proposed", "Sample"]}
        tools = tool_review(plans, {"checks": {"PLAN-001": profiles}}, self.plans)
        self.assertIn("[W1 · EX-900/run](../exercises/ex/EX-900.md)", tools)

    def test_mixed_competency_model(self):
        plans = load_plans()
        pilot = plans["count"]
        for step in pilot["activities"]:
            step.pop("software", None)
            step.pop("exercise", None)
        for step in pilot["lecture"]["activities"] + pilot["checks"]:
            step.pop("software", None)
        pilot["exercises"] = self.plan()["exercises"]
        step = pilot["activities"][0]
        old = step["id"]
        step.update(exercise="EX-900", id="EX-900/run")
        for activity in pilot["activities"]:
            if "requires" in activity:
                activity["requires"] = [step["id"] if k == old else k for k in activity["requires"]]
        for check in pilot["checks"]:
            if check.get("checkpoint") == old:
                check["checkpoint"] = step["id"]
        db = model(plans, pilot, load_competencies())
        self.addCleanup(db.close)
        minutes, = db.execute("SELECT minutes FROM item WHERE id='EX-900/run'").fetchone()
        self.assertEqual(minutes, step["minutes"])

    def test_invalid_schedules(self):
        for old, new, message in (
            ('"EX-900"', '"EX-998"', "Invalid EX reference"),
            ('"EX-900/judge"', '"judge"', "checkpoint"),
            ('"EX-900/judge"', '"EX-900/missing"', "checkpoint"),
            ('["prepare"]', '["EX-900/judge"]', "earlier activities"),
            ("minutes = 80", "minutes = 81", "exercise budget"),
            ("minutes = 80", 'minutes = 80, id = "inline"', "Inline activity"),
            ('activities = [', 'activities = [{ exercise = "EX-900", minutes = 80, investigation = 2 },',
             "Repeated exercise"),
        ):
            with self.subTest(new=new), self.assertRaisesRegex(ValueError, message):
                self.source.write_text(PLAN.replace(old, new))
                self.plan()
        self.source.write_text(PLAN)
        for old, new, message in (
            ("lab-01", "lab-02", "another lab"),
            ('["run"]', '["judge"]', "earlier activities"),
            ('["run"]', '["missing"]', "earlier activities"),
            ('id = "run"', 'id = "judge"', "duplicate ID"),
            ("draft", "implemented", "directory"),
            ('"draft"', '"draft",\n  directory = "fake"', "Invalid implementation"),
            ('"draft"', '"implemented",\n  directory = "../escape"', "directory"),
        ):
            with self.subTest(new=new), self.assertRaisesRegex(ValueError, message):
                self.exercise.write_text(EX.replace(old, new))
                self.plan()

    def test_authored_fields_cannot_fake_pins_or_local_activities(self):
        for field in ('lab_pin = "fake"', 'exercises = {}'):
            self.source.write_text(PLAN + "& { " + field + " }")
            with self.assertRaisesRegex(ValueError, "derived fields"):
                self.plan()
        standalone = PLAN.replace('"prepare"', '"EX-999/fake"')
        lecture = PLAN + '& { lecture.activities = [{ id = "EX-999/fake" }] }'
        for source in (standalone, lecture):
            self.source.write_text(source)
            with self.assertRaisesRegex(ValueError, "reserved"):
                self.plan()

    def test_standalone_outline_without_catalogues(self):
        self.source.write_text('{ title = "Standalone", problem = "What happened?" }\n')
        self.assertIn("No exercises scheduled", render(self.plan()))
        self.assertNotIn("SV-", views(load_plans(self.plans), self.plans)[self.plans / "README.md"])

    def test_pinned_directory_check_and_checkout_independent_brief(self):
        def git(folder, *args):
            return subprocess.check_output(["git", "-C", folder, *args], text=True).strip()

        git(self.course, "init", "-q")
        lab = self.course / "labs/lab-01"
        fixture = lab / "exercises/compare/README.md"
        fixture.parent.mkdir(parents=True)
        fixture.write_text("Instructions")
        git(lab.parent, "init", "-q")
        git(lab, "add", "exercises")
        git(lab, "-c", "user.name=Test", "-c", "user.email=test@example.org", "commit", "-qm", "Test")
        pin = git(lab, "rev-parse", "HEAD")
        git(self.course, "update-index", "--add", "--cacheinfo", f"160000,{pin},labs")
        source = EX.replace('"draft"', '"implemented",\n  directory = "exercises/compare"')
        self.exercise.write_text(source)
        with redirect_stderr(StringIO()) as checked:
            plan = self.plan()
        self.assertIn("directory verified", checked.getvalue())
        self.assertEqual(plan["lab_pin"], pin)
        self.assertIn("unverified", render(plan))
        with redirect_stderr(StringIO()):
            self.assertIn("Validated 1", check_sources(self.plans))
        changed = lab / "plan.ncl"
        changed.write_text("{}")
        with self.assertRaisesRegex(ValueError, "sources differ"):
            check_sources(self.plans)
        changed.unlink()
        hidden = self.course / "private"
        lab.parent.rename(hidden)
        with redirect_stderr(StringIO()) as absent:
            self.assertEqual(render(plan), render(self.plan()))
        self.assertIn("directory unchecked", absent.getvalue())
        hidden.rename(lab.parent)
        missing = "1" * 40
        git(self.course, "update-index", "--cacheinfo", f"160000,{missing},labs")
        with self.assertRaisesRegex(ValueError, "Expected labs checkout"):
            check_sources(self.plans)
        with self.assertRaisesRegex(ValueError, "Missing labs commit"):
            self.plan()
        git(self.course, "update-index", "--cacheinfo", f"160000,{pin},labs")
        (lab / "exercises/untracked").mkdir()
        self.exercise.write_text(source.replace("exercises/compare", "exercises/untracked"))
        with self.assertRaisesRegex(ValueError, "Missing directory"):
            self.plan()


if __name__ == "__main__":
    unittest.main()
