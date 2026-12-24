"""Check the course-only migration path and the optional pinned lab checkout."""
from contextlib import redirect_stderr
from io import StringIO
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import unittest

from plans import check_directory, check_sources, load_plans, validate
from render_briefs import exercise_requirements, generate, render
from render_competencies import load_competencies, model
from render_readiness import build_status, evidence, input_revision
from render_scope import views
from render_tools import render as tool_review
from simulate_workload import schedule


PLAN = """{
  title = "Pilot",
  question = "Which input would distinguish the repairs?",
  candidates = ["LAB-01/EX-99"],
  lab = import "../../../../labs/lab-01/lab/lab.ncl",
  outcomes = [
    {
      id = "OUT-01",
      level = "Evaluate",
      requires = [],
      action = "Compare.",
      criterion = "Use counts.",
      limit = "One poll.",
      targets = ["CMP-004"],
      rationale = "A worked case supplies the choice.",
    },
  ],
  checks = [
    {
      id = "prediction",
      checkpoint = "LAB-01/EX-01/run",
      outcomes = ["OUT-01"],
      kind = "Sample",
      evidence = "Prediction",
      limit = "On paper",
      no_software = "Read the prediction.",
    },
    {
      id = "verdict",
      checkpoint = "LAB-01/EX-01/judge",
      outcomes = ["OUT-01"],
      kind = "Sample",
      evidence = "Counts",
      limit = "One input",
      software_need = "Supply two independent replay inputs.",
    },
  ],
}
"""

LAB = """{
  id = "LAB-01",
  minutes = 180,
  routine_minutes = 80,
  environment = "Local replay",
  stack = ["TOOL-024"],
  exercises = ["EX-01"],
}
"""

EX = """{
  minutes = 100,
  id = "EX-01",
  student = { title = "Compare", sections = [{ heading = "Run", text = "Compare." }] },
  requires = [],
  instructor = { evidence = ["Report the verdict."] },
  capabilities = {
    replay = "Run each candidate on a fresh pair.",
  },
  activities = [
    {
      id = "run",
      minutes = 70,
      task = "Run the two candidates.",
      support = "Show the runner.",
      outcomes = ["OUT-01"],
      operations = [{action = "Run both.", result = "Two counts.", role = "guided", tools = ["TOOL-024"]}],
    },
    {
      id = "judge",
      minutes = 30,
      requires = ["run"],
      task = "Give each verdict.",
      support = "Ask about totals.",
      outcomes = ["OUT-01"],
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
        self.source = self.plans / "plan/PLAN-01/plan.ncl"
        self.exercise = self.course / "labs/lab-01/lab/exercises/exercise-01/exercise.ncl"
        for path, text in ((self.source, PLAN), (self.exercise, EX)):
            path.parent.mkdir(parents=True)
            path.write_text(text)
        self.lab = self.exercise.parents[2] / "lab.ncl"
        self.lab.write_text(LAB)

    def plan(self):
        return load_plans(self.plans)["PLAN-01"]

    def test_exercise_and_activity_problems_render_once(self):
        case = 'problem = { context = "Poll", observed = "%s", expected = "Tie", stakes = "Vote" },'
        self.exercise.write_text(EX.replace("minutes = 100,", "minutes = 100," + case % "Wrong split")
                                 .replace("minutes = 70,", "minutes = 70," + case % "Wrong total"))
        plans = load_plans(self.plans)
        page = views(plans, self.plans)[self.source.with_name("README.md")]
        for observation in ("Wrong split", "Wrong total"):
            self.assertEqual(page.count(observation), 1)

    def test_outcomes_resolve_only_in_the_owning_plan(self):
        self.exercise.write_text(EX.replace("OUT-01", "OUT-99"))
        with self.assertRaisesRegex(ValueError, "Invalid outcome references.*OUT-99"):
            self.plan()
        self.exercise.write_text(EX)
        for source, error in [
            (PLAN.replace("requires = []", 'requires = ["OUT-01"]'), "prerequisite"),
            (PLAN.replace("CMP-004", "CMP-999"), "unknown catalogue"),
            (PLAN.replace("OUT-01", "PLAN-01/OUT-01"), "contract"),
        ]:
            self.source.write_text(source)
            with self.assertRaisesRegex(ValueError, error):
                self.plan()

    def test_public_outcome_references_without_labs(self):
        (self.course / "labs").rename(self.course / "private")
        self.assertIn("unavailable", check_sources(self.plans))
        for source in [
            PLAN.replace('outcomes = ["OUT-01"]', 'outcomes = ["OUT-99"]', 1),
            PLAN + '& { lecture.activities = [{ id = "poll", outcomes = ["OUT-99"] }] }',
        ]:
            self.source.write_text(source)
            with self.assertRaisesRegex(ValueError, "Invalid outcome references.*OUT-99"):
                check_sources(self.plans)

    def test_foreign_plan_with_same_local_number(self):
        (self.course / "labs").rename(self.course / "private")
        for source in [
            PLAN.replace('outcomes = ["OUT-01"]', 'outcomes = ["PLAN-02/OUT-01"]', 1),
            PLAN + '& { lecture.activities = [{ id = "poll", outcomes = ["PLAN-02/OUT-01"] }] }',
            PLAN.replace('requires = []', 'requires = ["PLAN-02/OUT-01"]'),
        ]:
            self.source.write_text(source)
            with self.assertRaisesRegex(ValueError, "PLAN-01.*PLAN-02/OUT-01"):
                check_sources(self.plans)

    def test_duplicate_outcome_definition(self):
        plan = self.plan()
        plan["outcomes"].append(plan["outcomes"][0])
        with self.assertRaisesRegex(ValueError, "duplicate ID"):
            validate({"PLAN-01": plan})

    def test_shared_schedule(self):
        plans = load_plans(self.plans)
        plan = plans["PLAN-01"]
        self.assertEqual([a["id"] for a in plan["activities"]], ["LAB-01/EX-01/run", "LAB-01/EX-01/judge"])
        self.assertEqual([a.get("requires") for a in plan["activities"]], [[], ["LAB-01/EX-01/run"]])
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
        tools = tool_review(plans, {"checks": {"PLAN-01": profiles}}, self.plans)
        self.assertIn("[W1 · LAB-01/EX-01/run](../plans/plan/PLAN-01/README.md#operations-and-tools)", tools)

    def test_mixed_schedule_retains_draft_budget_and_capabilities(self):
        self.lab.write_text(LAB.replace("180", "190").replace('"EX-01"', '"EX-01", "EX-02"'))
        draft = self.exercise.parent.parent / "exercise-02/exercise.ncl"
        draft.parent.mkdir()
        draft.write_text("""{
          id = "EX-02", draft = true, minutes = 10,
          capabilities = { reset = "Supply a fresh poll." },
          student = { title = "Reset", sections = [{ heading = "Try", text = "Reset." }] },
        }""")
        plan = self.plan()
        self.assertEqual(plan["lab"]["tasks"][-1], [10, "Reset"])
        self.assertEqual(exercise_requirements(plan)["LAB-01/EX-02"],
                         ([], ["LAB-01/EX-02/reset"]))
        self.assertEqual(build_status(plan), "unavailable")
        self.assertIn("Reset · 10 min", render(plan))

    def test_shared_routine_requires_the_full_time_allocation(self):
        self.lab.write_text(LAB.replace("180", "170").replace("= 80", "= 70"))
        with self.assertRaisesRegex(ValueError, "shared routine"):
            self.plan()

    def test_mixed_competency_model(self):
        plans = load_plans()
        pilot = plans["count"]
        step = pilot["activities"][0]
        self.assertEqual(step["exercise"], "LAB-07/EX-01")
        db = model(plans, pilot, load_competencies())
        self.addCleanup(db.close)
        minutes, = db.execute("SELECT minutes FROM item WHERE id='LAB-07/EX-01/start'").fetchone()
        self.assertEqual(minutes, step["minutes"])

    def test_wrong_lab_week(self):
        self.lab.write_text(LAB.replace("LAB-01", "LAB-02"))
        with self.assertRaisesRegex(ValueError, "Expected LAB-01, found LAB-02"):
            self.plan()

    def test_invalid_schedules(self):
        for old, new, message in (
            ('"LAB-01/EX-01/judge"', '"judge"', "checkpoint"),
            ('"LAB-01/EX-01/judge"', '"LAB-01/EX-01/missing"', "checkpoint"),
        ):
            with self.subTest(new=new), self.assertRaisesRegex(ValueError, message):
                self.source.write_text(PLAN.replace(old, new))
                self.plan()
        self.source.write_text(PLAN)
        for old, new, message in (
            ("minutes = 100", "minutes = 101", "exercise budget"),
            ('["run"]', '["EX-02/run"]', "out-of-order"),
            ('id = "EX-01"', 'id = "EX-02"', "expected EX-01"),
            ('["run"]', '["judge"]', "out-of-order"),
            ('["run"]', '["missing"]', "out-of-order"),
            ('id = "judge"', 'id = "run"', "Duplicate ID"),
        ):
            with self.subTest(new=new), self.assertRaisesRegex(ValueError, message):
                self.exercise.write_text(EX.replace(old, new))
                self.plan()

    def test_authored_fields_cannot_fake_pins_or_local_activities(self):
        for field in ('lab_pin = "fake"', 'exercises = {}'):
            self.source.write_text(PLAN + "& { " + field + " }")
            with self.assertRaisesRegex(ValueError, "derived fields"):
                self.plan()
        standalone = PLAN + "& { activities = [] }"
        lecture = PLAN + '& { lecture.activities = [{ id = "LAB-01/EX-99/fake" }] }'
        for source in (standalone, lecture):
            self.source.write_text(source)
            with self.assertRaisesRegex(ValueError, "reserved|derived fields"):
                self.plan()

    def test_standalone_outline_without_catalogues(self):
        self.source.write_text('{ title = "Standalone", question = "What happened?" }\n')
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
        self.lab.write_text(LAB.replace("EX-01", "EX-02"))
        with self.assertRaisesRegex(ValueError, "sources differ"):
            self.plan()


if __name__ == "__main__":
    unittest.main()
