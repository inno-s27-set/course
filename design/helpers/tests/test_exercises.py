"""Check weekly plans and the pinned lab checkout."""
from contextlib import redirect_stderr
from io import StringIO
from pathlib import Path
from shutil import rmtree
import subprocess
from tempfile import TemporaryDirectory
import unittest

from plans import check_directory, check_sources, load_plans, load_registry, validate
from render.render_briefs import generate, render
from render.render_competencies import load_competencies, model
from render.render_readiness import build_status, evidence, input_revision
from render.render_scope import views
from render.render_tools import render as tool_review
from simulate_workload import schedule

from .exercise_sources import EX, LAB, PLAN


class ExerciseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        # A stable path lets the export cache recheck the same registry wrapper.
        cls.course = Path(cls.enterClassContext(TemporaryDirectory())) / "course"

    def setUp(self):
        self.course.mkdir()
        self.addCleanup(rmtree, self.course)
        self.design = self.course / "design"
        self.plans = self.design / "plans"
        self.source = self.plans / "plan/PLAN-01/plan.ncl"
        self.exercise = self.course / "labs/lab-01/lab/exercises/exercise-01/exercise.ncl"
        self.lab = self.exercise.parents[2] / "lab.ncl"
        self.write_course()

    def write_course(self):
        for path, text in ((self.source, PLAN), (self.exercise, EX)):
            path.parent.mkdir(parents=True)
            path.write_text(text)
        (self.design / "contracts.ncl").symlink_to(Path(__file__).parents[2] / "contracts.ncl")
        (self.design / "catalog-contracts.ncl").symlink_to(Path(__file__).parents[2] / "catalog-contracts.ncl")
        (self.design / "registry-ids.ncl").symlink_to(Path(__file__).parents[2] / "registry-ids.ncl")
        (self.design / "registry.ncl").write_text(f'import "{Path(__file__).parents[2]}/registry.ncl"')
        self.lab.write_text(LAB)

    def plan(self):
        return load_plans(self.plans)["PLAN-01"]

    def test_registry_edits_are_local_to_one_checkout(self):
        original = load_registry(self.design)
        registry = self.design / "registry.ncl"
        registry.write_text(f'({registry.read_text()}) & {{ marker = import "marker.ncl" }}')
        marker = self.design / "marker.ncl"
        for value in (1, 2):
            marker.write_text(str(value))
            self.assertEqual(load_registry(self.design)["marker"], value)

        self.exercise.write_text("{}")
        self.lab.write_text("{}")
        rmtree(self.course)
        self.write_course()
        self.assertFalse(marker.exists())
        self.assertEqual(load_registry(self.design), original)
        self.assertEqual(self.exercise.read_text(), EX)
        self.assertEqual(self.lab.read_text(), LAB)

    def test_local_and_qualified_keys_follow_the_same_contract(self):
        for old, new in (
            ('prediction', 'BadKey'),
            ('"run"', '"ACT@LAB-01//EX-01//run-"'),
            ('"run"', '"ACT@LAB-01//run"'),
            ('"run-both"', '"OP@LAB-01//EX-01//ACT:run--case//run-both"'),
        ):
            with self.subTest(new=new), self.assertRaisesRegex(ValueError, "contract"):
                self.exercise.write_text(EX.replace(old, new))
                self.plan()

    def test_exercise_problem_renders_once(self):
        case = 'problem = { context = "Poll", observed = "%s", expected = "Tie", stakes = "Vote" },'
        self.exercise.write_text(EX.replace("minutes = 100,", "minutes = 100," + case % "Wrong split"))
        plans = load_plans(self.plans)
        page = views(plans, self.plans)[self.source.with_name("README.md")]
        self.assertEqual(page.count("Wrong split"), 1)

    def test_weekly_intent_is_independent_of_scheduled_practice(self):
        self.assertNotIn("outcomes", self.plan())
        self.source.write_text("""
            let r = import "../../../registry.ncl" in
            let intent = {
              knowledge.explain = [r.principles.moving-preserves-total],
              knowledge.apply = [r.principles.moving-preserves-total],
              tools = [r.tools.psql],
              levels = [r.competencies.inspect-stored-state.indicators.compare-rows.levels.basic],
            } in
            {
              inputs.assumed = intent,
              outcomes.expected = intent,
            }
        """)
        plan = self.plan()
        for group in (plan["inputs"]["assumed"], plan["outcomes"]["expected"]):
            self.assertEqual(group, {
                "knowledge": {action: ["PRIN@TOPIC:database//moving-preserves-total"]
                              for action in ("explain", "apply")},
                "tools": ["TOOL@TOPIC:database//psql"],
                "levels": ["LVL@CMP:inspect-stored-state//compare-rows/basic"],
            })

    def test_unresolved_background_and_open_targets(self):
        self.source.write_text(PLAN + """& {
          inputs.assumed.background = [{
            item = { unresolved = "Java" }, scope = "Run supplied programs", source = "Entry survey",
          }],
          outcomes.expected = { knowledge = {}, levels = [], tools = [] },
        }""")
        plan = self.plan()
        self.assertEqual(plan["inputs"]["assumed"]["background"], [
            {"item": {"unresolved": "Java"}, "scope": "Run supplied programs", "source": "Entry survey"},
        ])
        self.assertEqual(plan["outcomes"]["expected"], {"knowledge": {}, "levels": [], "tools": []})

    def test_invalid_weekly_intent(self):
        for field in (
            "targets = []", "outcomes = []", "inputs.checked = []",
            'inputs.assumed.tools = ["TOOL@TOPIC:database//psql"]',
            'inputs.assumed.background = [{ item = { unresolved = " " }, scope = "Run", source = "Guide" }]',
            'outcomes.expected.knowledge = [{ item = r.concepts.authorization, actions = ["apply"] }]',
            'outcomes.expected.competencies = []', 'inputs.assumed.knowledge = []',
            'inputs.assumed.knowledge.know = [r.concepts.authorization]',
            'inputs.assumed.knowledge.apply = [r.concepts.authorization, r.concepts.authorization]',
            'outcomes.expected.knowledge.recall = [r.tools.psql]',
            'outcomes.expected.knowledge.apply = [{ id = "PRIN@TOPIC:database//missing" }]',
            'outcomes.expected.levels = [r.competencies.inspect-stored-state]',
            'inputs.assumed.levels = [{ id = "LVL@CMP:inspect-stored-state//missing/basic" }]',
        ):
            with self.subTest(field=field), self.assertRaises(ValueError):
                self.source.write_text('let r = import "../../../registry.ncl" in ' + PLAN + "& {" + field + "}")
                self.plan()

    def test_obsolete_weekly_groups_in_loaded_plans(self):
        plan = self.plan()
        for section, field in (("inputs", "assumed"), ("outcomes", "expected")):
            for obsolete in ("knowledge", "competencies", "concepts", "principles"):
                changed = dict(plan, **{section: {field: {obsolete: []}}})
                with self.subTest(section=section, obsolete=obsolete), self.assertRaises(ValueError):
                    validate({"PLAN-01": changed})

    def test_direct_check_items_are_validated(self):
        self.exercise.write_text(EX.replace('prompt =', 'items = ["CMP:missing"], prompt ='))
        with self.assertRaisesRegex(ValueError, "contract"):
            self.plan()

    def test_duplicate_schedule_id(self):
        plan = self.plan()
        plan["checks"].append(plan["checks"][0])
        with self.assertRaisesRegex(ValueError, "duplicate ID"):
            validate({"PLAN-01": plan})

    def test_removed_exercise_fields_are_rejected(self):
        for field in ("requires = []", "capabilities = {}", 'instructor.evidence = ["Compare."]'):
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, "contract"):
                self.exercise.write_text(EX.replace("minutes = 100,", f"minutes = 100, {field},"))
                self.plan()

    def test_shared_schedule(self):
        plans = load_plans(self.plans)
        plan = plans["PLAN-01"]
        self.assertEqual([a["id"] for a in plan["activities"]], ["ACT@LAB-01//EX-01//run", "ACT@LAB-01//EX-01//judge"])
        self.assertEqual([a.get("requires") for a in plan["activities"]], [[], ["ACT@LAB-01//EX-01//run"]])
        self.assertEqual(schedule(plan, 5, 10)["last"], 135)
        guide = views(plans, self.plans)[self.source.with_name("activities.md")]
        self.assertIn("ACT@LAB-01//EX-01//judge", guide)
        self.assertNotIn("SV-", guide)
        generate(self.design)
        generate(self.design, check=True)
        brief = self.source.with_name("brief.md").read_text()
        self.assertNotIn("EX@LAB-01//EX-99", guide + brief)
        self.assertEqual(brief.count("Run the two candidates."), 1)
        self.assertIn("unverified", brief)
        self.assertEqual(build_status(plan), "unverified")
        self.assertEqual(evidence(plan, "x", {})[:2], ("Unknown", "Unknown"))
        revision = input_revision(plan, {}, {}, self.design)
        self.exercise.write_text(EX.replace("two candidates", "new input"))
        self.assertNotEqual(revision, input_revision(plan, {}, {}, self.design))
        profiles = {c["id"]: ["Proposed", "Sample"] for c in plan["checks"]}
        tools = tool_review(plans, {"checks": {"PLAN-01": profiles}}, self.plans)
        self.assertIn("[W1 · ACT@LAB-01//EX-01//run](../plans/plan/PLAN-01/evidence.md#operations-and-tools)", tools)

    def test_mixed_schedule_retains_draft_budget(self):
        self.lab.write_text(LAB.replace("180", "190").replace(
            'exercises = {', 'exercises = { EX-02 = import "exercises/exercise-02/exercise.ncl",'))
        draft = self.exercise.parent.parent / "exercise-02/exercise.ncl"
        draft.parent.mkdir()
        draft.write_text("""{
          draft = true, minutes = 10,
          student = { title = "Reset", sections = [{ heading = "Try", text = "Reset." }] },
        }""")
        plan = self.plan()
        self.assertEqual(plan["lab"]["tasks"][-1], [10, "Reset"])
        self.assertEqual(build_status(plan), "unavailable")
        self.assertIn("Reset · 10 min", render(plan))

    def test_shared_routine_and_independent_budget(self):
        self.assertEqual(self.plan()["lab"]["routine-minutes"], 80)
        for budget in (179, 181):
            self.lab.write_text(LAB.replace("180", str(budget)))
            with self.subTest(budget=budget), self.assertRaisesRegex(ValueError, f"allocated 180 of {budget}"):
                self.plan()
        self.lab.write_text(LAB.replace("180", "100, routine = false"))
        self.assertEqual(self.plan()["lab"]["routine-minutes"], 0)

    def test_mixed_competency_model(self):
        plans = load_plans()
        pilot = plans["count"]
        step = pilot["activities"][0]
        self.assertEqual(step["exercise"], "EX@LAB-07//EX-01")
        db = model(plans, pilot, load_competencies())
        self.addCleanup(db.close)
        minutes, = db.execute("SELECT minutes FROM item WHERE id='ACT@LAB-07//EX-01//start'").fetchone()
        self.assertEqual(minutes, step["minutes"])

    def test_inline_schedule_has_no_directory_identity(self):
        self.source.write_text('{ lab = ' + LAB.replace('import "exercises/', 'import "../../../../labs/lab-01/lab/exercises/') + '}')
        with self.assertRaisesRegex(ValueError, "import the schedule"):
            self.plan()

    def test_wrong_lab_week(self):
        self.lab.parents[1].rename(self.course / "labs/lab-02")
        self.source.write_text(PLAN.replace("lab-01", "lab-02"))
        with self.assertRaisesRegex(ValueError, "Expected LAB-01, found LAB-02"):
            self.plan()

    def test_invalid_schedules(self):
        for old, new, message in (
            ('verdict = {', 'verdict = { checkpoint = "judge",', "contract"),
            ('verdict = {', 'verdict = { eligible = false,', "contract"),
            ("minutes = 100", "minutes = 101", "exercise budget"),
            ('["run"]', '["ACT@LAB-01//EX-02//run"]', "out-of-order"),
            ('minutes = 100', 'minutes = 100, id = "EX-02"', "merge"),
            ('["run"]', '["judge"]', "out-of-order"),
            ('["run"]', '["missing"]', "out-of-order"),
            ('["run", "judge"]', '["run", "run"]', "contract"),
        ):
            with self.subTest(new=new), self.assertRaisesRegex(ValueError, message):
                self.exercise.write_text(EX.replace(old, new))
                self.plan()

    def test_authored_fields_cannot_fake_pins_or_local_activities(self):
        for field in ('lab_pin = "fake"', 'lab-pin = "fake"', 'exercises = {}'):
            self.source.write_text(PLAN + "& { " + field + " }")
            with self.assertRaisesRegex(ValueError, "derived fields"):
                self.plan()
        standalone = PLAN + "& { activities = [] }"
        lecture = PLAN + '& { lecture.activities = [{ id = "ACT@LAB-01//EX-99//fake" }] }'
        for source in (standalone, lecture):
            self.source.write_text(source)
            with self.assertRaisesRegex(ValueError, "reserved|derived fields|contract"):
                self.plan()

    def test_standalone_outline_without_catalogues(self):
        self.source.write_text('{ lecture.question = "What happened?" }\n')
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
        self.assertEqual(plan["lab-pin"], pin)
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
        hidden = self.course / "assessment"
        lab.parent.rename(hidden)
        with self.assertRaisesRegex(ValueError, "Missing labs checkout"):
            check_sources(self.plans)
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
        other.write_text(EX)
        with self.assertRaisesRegex(ValueError, "Missing directory"):
            check_directory(self.course, lab.name, pin, "lab/exercises/exercise-02")
        self.lab.write_text(LAB.replace("EX-01", "EX-02").replace("exercise-01", "exercise-02"))
        with self.assertRaisesRegex(ValueError, "sources differ"):
            self.plan()


if __name__ == "__main__":
    unittest.main()
