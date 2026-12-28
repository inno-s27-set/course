"""Test weekly review coverage using synthetic evidence, never a live build."""
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from plans import HELPERS, load_plans
from render.render_briefs import exercise_requirements
from render.render_competencies import load_competencies
from render.render_readiness import design_gaps, evidence, input_revision, render


class ReadinessTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._plan = load_plans()["persistence"]
        cls._profiles = load_competencies()["checks"]["persistence"]
        cls._requirements = exercise_requirements(cls._plan)

    def setUp(self):
        self.plan = deepcopy(self._plan)
        self.profiles = deepcopy(self._profiles)
        self.requirements = deepcopy(self._requirements)
        for exercise in self.plan["exercises"].values():
            exercise["implementation"] = "implemented"
        self.plan["lab-pin"] = "a" * 40
        self.plan["lab"]["environment"] = "laptop-and-staging-v1"
        self.record = {
            "review": {"reviewer": "Instructor", "revision": "current", "verdict": "accepted",
                       "decisions": "Prediction precedes help", "evidence": "Control distinguishes absence"},
            "rehearsal": {"revision": "current", "build": "a" * 40, "environment": "laptop-and-staging-v1",
                          "observer": "Tester", "minutes": 97, "deviations": [], "verdict": "passed",
                          "capabilities": {cap: "provided" for _, caps in self.requirements.values() for cap in caps},
                          "observations": {step["id"]: {"result": "Synthetic measurement"}
                                           for step in self.plan["activities"]}},
        }

    def evaluate(self, record):
        return evidence(self.plan, self.requirements, "current", record)

    def test_summary_and_pilot_comparison(self):
        page = render()
        self.assertEqual(page.count("](#week-"), len(load_plans()))
        self.assertIn("| [1](#week-1) | Complete | Complete | Complete | Complete | Unknown | Unknown | pinned |", page)
        self.assertIn("| [2](#week-2) | Complete | Gaps | Complete | Complete | Unknown | Unknown | pinned |", page)
        self.assertIn("CHECK@QUIZ-02//q1 assessment levels unresolved", page)
        self.assertIn("| [3](#week-3) | Complete | Gaps | Complete | Gaps |", page)
        self.assertIn("EX@LAB-03//EX-01 incomplete checkpoint", page)
        self.assertIn("| [7](#week-7) | Complete | Gaps | Gaps | Complete |", page)
        self.assertIn("staff-tools unknown", page)
        self.assertIn("Reviewed absence", page)
        self.assertIn("Inapplicable to the defense", page)

    def test_staff_supply_can_be_known_empty(self):
        tools = self.plan["lab"]["instructor"]["staff-tools"]
        tools["ACT@LAB-03//EX-02//recover"] = []
        self.assertNotIn("staff-tools unknown", design_gaps(self.plan, self.profiles)[2])
        del tools["ACT@LAB-03//EX-02//recover"]
        self.assertIn("staff-tools unknown", design_gaps(self.plan, self.profiles)[2])

    def test_staff_supply_is_unknown_for_an_exercise_without_activities(self):
        self.plan["exercises"]["EX@LAB-03//EX-05"] = dict(implementation="draft")
        self.assertIn("staff-tools unknown", design_gaps(self.plan, self.profiles)[2])

    def test_paper_question_and_partial_checkpoint(self):
        question = self.plan["quiz-questions"][0]
        check = self.plan["checks"][0]

        def gaps():
            return [gap for gap in design_gaps(self.plan, self.profiles)[2] if "assessed tools" in gap]

        self.assertEqual(gaps(), [])
        del question["operations"][0]["tools"]["targeted"]
        del check["operations"][0]["tools"]
        self.assertEqual(gaps(), [f"{question['id']} assessed tools unknown", f"{check['id']} assessed tools unknown"])
        self.profiles[check["id"]] = ["Proposed", "Practice"]
        self.assertEqual(gaps(), [f"{question['id']} assessed tools unknown"])

    def test_unknown_tools_and_incomplete_coverage(self):
        del self.plan["activities"][0]["operations"][0]["tools"]
        self.plan["activities"][0].pop("exercise")
        _, _, activities, software = design_gaps(self.plan, self.profiles)
        self.assertIn("ACT@LAB-03//EX-01//baseline lacks tools for OP@LAB-03//EX-01//ACT:baseline//start-inspect-lookup", activities)
        self.assertIn("Specify software needs for lab ACT@LAB-03//EX-01//baseline.", software)

    def test_build_never_implies_review_or_rehearsal(self):
        self.assertEqual(self.evaluate({})[:2], ("Unknown", "Unknown"))
        del self.record["review"]["decisions"]
        self.assertEqual(self.evaluate(self.record)[0], "Incomplete")
        self.record["review"]["revision"] = "old"
        self.assertEqual(self.evaluate(self.record)[0], "Stale")

    def test_timed_walkthrough(self):
        self.assertEqual(self.evaluate(self.record), ("Accepted", "Passed in 97 min", []))
        for key, value in (("revision", "old"), ("build", "b" * 40), ("environment", "other")):
            run = deepcopy(self.record)
            run["rehearsal"][key] = value
            self.assertEqual(self.evaluate(run)[1], "Stale")
        for key, value in (("minutes", 101), ("minutes", True), ("minutes", 0), ("deviations", ["lost vote"]),
                           ("observations", {}), ("capabilities", {}), ("observer", ""), ("verdict", "failed")):
            run = deepcopy(self.record)
            run["rehearsal"][key] = value
            self.assertEqual(self.evaluate(run)[1], "Incomplete")
        self.record["rehearsal"]["capabilities"]["CAP@LAB-03//EX-03//lookup"] = "missing"
        self.assertEqual(self.evaluate(self.record)[1], "Incomplete")

    def test_repeated_observations_and_absent_capabilities(self):
        run = self.record["rehearsal"]
        self.plan["activities"].append({"id": "repeat"})
        self.assertEqual(self.evaluate(self.record)[1], "Incomplete")
        run["observations"]["repeat"] = run["observations"]["ACT@LAB-03//EX-04//repair"]
        self.assertEqual(self.evaluate(self.record)[1], "Passed in 97 min")
        self.requirements.clear()
        del run["capabilities"]
        self.assertEqual(self.evaluate(self.record)[1], "Incomplete")
        run["capabilities"] = {}
        self.assertEqual(self.evaluate(self.record)[1], "Passed in 97 min")

    def test_unresolved_learning_links(self):
        self.plan["checks"][0]["operations"][0]["competencies"] = ["LVL@CMP:missing//compare-rows/basic"]
        gaps = design_gaps(self.plan, {})[1]
        self.assertTrue(any("CMP:missing" in gap for gap in gaps))
        self.assertTrue(any("../curriculum/competencies.ncl" in gap for gap in gaps))

    def test_input_revision_tracks_authored_sources(self):
        with TemporaryDirectory() as folder:
            root = Path(folder) / "design"
            paths = ["plans/plan/PLAN-03/plan.ncl", "competencies/cmp/inspect-stored-state.ncl"]
            paths.extend(["../labs/lab-03/lab/lab.ncl",
                          "../labs/lab-03/lab/exercises/exercise-02/exercise.ncl"])
            for path in paths:
                (root / path).parent.mkdir(parents=True, exist_ok=True)
                (root / path).write_bytes((HELPERS.parent / path).read_bytes())
            lecture = "../lectures/lecture-03/lecture.ncl"
            (root / lecture).parent.mkdir(parents=True)
            (root / lecture).write_text("{}")
            paths.append(lecture)
            for name in ("session", "coverage"):
                path = f"../lectures/lecture-03/{name}.ncl"
                (root / path).write_text("{}")
                paths.append(path)
            previous = input_revision(self.plan, self.profiles, {}, root)
            self.plan["lab"]["instructor"]["delivery"] = "Rehearse the reset."
            changed = input_revision(self.plan, self.profiles, {}, root)
            self.assertNotEqual(previous, changed)
            previous = changed
            self.profiles["CHECK@LAB-03//EX-04//mount-demo"] = ["Agreed", "Sample"]
            changed = input_revision(self.plan, self.profiles, {}, root)
            self.assertNotEqual(previous, changed)
            previous = changed
            for path in paths:
                (root / path).write_text("changed")
                current = input_revision(self.plan, self.profiles, {}, root)
                self.assertNotEqual(previous, current)
                previous = current


if __name__ == "__main__":
    unittest.main()
