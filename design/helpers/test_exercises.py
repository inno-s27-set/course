"""Check the course-only migration path and the optional pinned lab checkout."""
from contextlib import redirect_stderr
from io import StringIO
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import unittest

from plans import check_directory, check_sources, load_plans
from render_briefs import exercise_requirements, generate, render
from render_competencies import load_competencies, model
from render_readiness import build_status, evidence, input_revision
from render_scope import views
from render_tools import render as tool_review
from simulate_workload import schedule


PLAN = """{
  title = "Pilot",
  problem = "Which input would distinguish the repairs?",
  candidates = ["LAB-01/EX-99"],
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
      exercise = "EX-01",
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
      checkpoint = "LAB-01/EX-01/judge",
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
  id = "EX-01",
  student = { title = "Compare", sections = [{ heading = "Run", text = "Compare." }] },
  requires = [],
  instructor = { evidence = ["Report the verdict."] },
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
        self.exercise = self.course / "labs/lab-01/lab/exercises/exercise-01/exercise.ncl"
        for path, text in ((self.source, PLAN), (self.exercise, EX)):
            path.parent.mkdir(parents=True)
            path.write_text(text)

    def plan(self):
        return load_plans(self.plans)["PLAN-001"]

    def test_shared_schedule(self):
        plans = load_plans(self.plans)
        plan = plans["PLAN-001"]
        self.assertEqual([a["id"] for a in plan["activities"]], ["prepare", "LAB-01/EX-01/run", "LAB-01/EX-01/judge"])
        self.assertEqual([a.get("requires") for a in plan["activities"]], [None, ["prepare"], ["LAB-01/EX-01/run"]])
        self.assertEqual(schedule(plan, 5, 10)["last"], 135)
        guide = views(plans, self.plans)[self.source.with_name("README.md")]
        self.assertIn("LAB-01/EX-01/judge", guide)
        self.assertNotIn("SV-", guide)
        generate(self.design)
        generate(self.design, check=True)
        brief = self.source.with_name("brief.md").read_text()
        self.assertNotIn("LAB-01/EX-99", guide + brief)
        self.assertEqual(brief.count("Run each candidate on a fresh pair."), 1)
        self.assertIn("Supply two independent", brief)
        self.assertIn("unverified", brief)
        requirements = exercise_requirements(plan)
        self.assertEqual(list(requirements), ["LAB-01/EX-01"])
        self.assertEqual(build_status(plan), "unverified")
        self.assertEqual(evidence(plan, requirements, "x", {})[:2], ("Unknown", "Unknown"))
        revision = input_revision(plan, {}, {}, self.design)
        self.exercise.write_text(EX.replace("fresh pair", "new input"))
        self.assertNotEqual(revision, input_revision(plan, {}, {}, self.design))
        profiles = {"prediction": ["Proposed", "Sample"], "verdict": ["Proposed", "Sample"]}
        tools = tool_review(plans, {"checks": {"PLAN-001": profiles}}, self.plans)
        self.assertIn("[W1 · LAB-01/EX-01/run](../plans/plan/PLAN-001/README.md#operations-and-tools)", tools)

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
        step.update(exercise="LAB-01/EX-01", id="LAB-01/EX-01/run")
        for activity in pilot["activities"]:
            if "requires" in activity:
                activity["requires"] = [step["id"] if k == old else k for k in activity["requires"]]
        for check in pilot["checks"]:
            if check.get("checkpoint") == old:
                check["checkpoint"] = step["id"]
        db = model(plans, pilot, load_competencies())
        self.addCleanup(db.close)
        minutes, = db.execute("SELECT minutes FROM item WHERE id='LAB-01/EX-01/run'").fetchone()
        self.assertEqual(minutes, step["minutes"])

    def test_invalid_schedules(self):
        for old, new, message in (
            ('"EX-01"', '"EX-1"', "Invalid lab exercise ID"),
            ('"EX-01"', '"EX-02"', "exercise-02"),
            ('"LAB-01/EX-01/judge"', '"judge"', "checkpoint"),
            ('"LAB-01/EX-01/judge"', '"LAB-01/EX-01/missing"', "checkpoint"),
            ('["prepare"]', '["LAB-01/EX-01/judge"]', "earlier activities"),
            ("minutes = 80", "minutes = 81", "exercise budget"),
            ("minutes = 80", 'minutes = 80, id = "inline"', "Inline activity"),
            ('activities = [', 'activities = [{ exercise = "EX-01", minutes = 80, investigation = 2 },',
             "Repeated exercise"),
        ):
            with self.subTest(new=new), self.assertRaisesRegex(ValueError, message):
                self.source.write_text(PLAN.replace(old, new))
                self.plan()
        self.source.write_text(PLAN)
        for old, new, message in (
            ('id = "EX-01"', 'id = "EX-02"', "expected EX-01"),
            ('["run"]', '["judge"]', "earlier activities"),
            ('["run"]', '["missing"]', "earlier activities"),
            ('id = "run"', 'id = "judge"', "duplicate ID"),
        ):
            with self.subTest(new=new), self.assertRaisesRegex(ValueError, message):
                self.exercise.write_text(EX.replace(old, new))
                self.plan()

    def test_authored_fields_cannot_fake_pins_or_local_activities(self):
        for field in ('lab_pin = "fake"', 'exercises = {}'):
            self.source.write_text(PLAN + "& { " + field + " }")
            with self.assertRaisesRegex(ValueError, "derived fields"):
                self.plan()
        standalone = PLAN.replace('"prepare"', '"LAB-01/EX-99/fake"')
        lecture = PLAN + '& { lecture.activities = [{ id = "LAB-01/EX-99/fake" }] }'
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
        fixture = self.exercise.with_name("README.md")
        fixture.write_text("Instructions")
        git(lab.parent, "init", "-q")
        git(lab, "add", "lab")
        git(lab, "-c", "user.name=Test", "-c", "user.email=test@example.org", "commit", "-qm", "Test")
        pin = git(lab, "rev-parse", "HEAD")
        git(self.course, "update-index", "--add", "--cacheinfo", f"160000,{pin},labs")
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
        with self.assertRaisesRegex(ValueError, "sources differ"):
            generate(self.design)
        self.assertFalse(self.source.with_name("brief.md").exists())
        changed.unlink()
        hidden = self.course / "private"
        lab.parent.rename(hidden)
        self.assertIn("unavailable", check_sources(self.plans))
        hidden.rename(lab.parent)
        missing = "1" * 40
        git(self.course, "update-index", "--cacheinfo", f"160000,{missing},labs")
        with self.assertRaisesRegex(ValueError, "Expected labs checkout"):
            check_sources(self.plans)
        with self.assertRaisesRegex(ValueError, "Missing labs commit"):
            check_directory(self.course, lab.name, missing, "lab/exercises/exercise-01")
        git(self.course, "update-index", "--cacheinfo", f"160000,{pin},labs")
        other = self.exercise.parent.parent / "exercise-02/exercise.ncl"
        other.parent.mkdir()
        other.write_text(EX.replace("EX-01", "EX-02"))
        with self.assertRaisesRegex(ValueError, "Missing directory"):
            check_directory(self.course, lab.name, pin, "lab/exercises/exercise-02")
        self.source.write_text(PLAN.replace("EX-01", "EX-02"))
        with self.assertRaisesRegex(ValueError, "sources differ"):
            self.plan()


if __name__ == "__main__":
    unittest.main()
