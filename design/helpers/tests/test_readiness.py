"""Test weekly review coverage using synthetic evidence, never a live build."""
from copy import deepcopy
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from plans import HELPERS, load_plans
from render.render_competencies import load_competencies
from render.render_readiness import design_gaps, evidence, input_revision, render, views, LEVELS


class ReadinessTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._plan = load_plans()["persistence"]
        cls._profiles = load_competencies()["checks"]["persistence"]

    def setUp(self):
        self.plan = deepcopy(self._plan)
        self.profiles = deepcopy(self._profiles)
        for exercise in self.plan["exercises"].values():
            exercise["implementation"] = "implemented"
        self.plan["lab-pin"] = "a" * 40
        self.record = {
            "expected-environment": "laptop-and-staging-v1",
            "review": {"reviewer": "Instructor", "revision": "current", "verdict": "accepted",
                       "decisions": "Prediction precedes help", "evidence": "Control distinguishes absence"},
            "rehearsal": {"revision": "current", "build": "a" * 40, "environment": "laptop-and-staging-v1",
                          "observer": "Tester", "minutes": 97, "deviations": [], "verdict": "passed",
                          "observations": {step["id"]: {"result": "Synthetic measurement"}
                                           for step in self.plan["activities"]}},
        }

    def evaluate(self, record):
        return evidence(self.plan, "current", record)

    def test_summary_and_pilot_comparison(self):
        page = render()
        self.assertEqual(page.count("](#week-"), len(load_plans()))
        self.assertIn("| [1](#week-1) | Complete | Complete | Complete | Complete | Unknown | Unknown | pinned |", page)
        self.assertIn("| [2](#week-2) | Complete | Gaps | Complete | Complete | Unknown | Unknown | pinned |", page)
        self.assertNotIn("CHECK@QUIZ-02//q1 assessment levels unresolved", page)
        self.assertIn("CHECK@QUIZ-02//q2 target needs review", page)
        self.assertIn("| [3](#week-3) | Complete | Gaps | Complete | Complete | Unknown | Unknown | pinned |", page)
        self.assertNotIn("EX@LAB-03//EX-01 incomplete checkpoint", page)
        self.assertIn("| [7](#week-7) | Complete | Gaps | Complete | Complete |", page)
        self.assertNotIn("staff-tools unknown", page)
        self.assertIn("Reviewed absence", page)
        self.assertIn("Inapplicable to the defense", page)

    def test_readiness_matches_review_for_every_week(self):
        pages = views()
        review = pages[HELPERS.parent / "plans/review.md"]
        page = pages[HELPERS.parent / "views/readiness.md"]
        self.assertEqual(page.count("](#week-"), len(load_plans()))
        for line in review.splitlines():
            if not line.startswith("| ["):
                continue
            week, *levels, judgment, run, build = line.strip("| ").split(" | ")
            missing = ", ".join(name for name, state in zip(LEVELS, levels) if state == "Gaps")
            self.assertIn(f"| {week} | {missing or 'None'} | {build} | {judgment} | {run} |", page)
        for line in review.splitlines():
            if line.startswith(("Input revision", "  - ", "- Lecture")):
                self.assertEqual(review.count(line), page.count(line))
        self.assertIn("staff walkthrough", page)
        self.assertIn("representative students", page)
        self.assertIn("never grant release approval", page)

    def test_review_record_follows_input_revision_and_outstanding_work(self):
        first, second = list(load_plans().values())[:2]
        first, second = deepcopy(first), deepcopy(second)
        second["outcomes"]["expected"].pop("scope")
        next(iter(second["exercises"].values()))["implementation"] = "draft"
        data = load_competencies()
        first["lab-pin"] = self.record["rehearsal"]["build"]
        self.record["rehearsal"]["minutes"] = 1
        self.record["rehearsal"]["observations"] = {
            step["id"]: {"result": "Observed"} for step in first["activities"]}
        with (
            TemporaryDirectory() as directory,
            patch("render.render_readiness.load_plans", return_value={p["key"]: p for p in (first, second)}),
            patch("render.render_readiness.load_competencies", return_value=data),
        ):
            root = Path(directory)
            (root / "competencies").symlink_to(HELPERS.parent / "competencies")
            folder = root / "plans/plan/PLAN-01"
            folder.mkdir(parents=True)
            source = folder / "plan.ncl"
            source.write_text("{}")
            key = first["key"]
            revision = input_revision(first, data["checks"][key], data["targets"][key], root)
            for field in ("review", "rehearsal"):
                self.record[field]["revision"] = revision
            (folder / "record.json").write_text(json.dumps(self.record))
            (folder / "review.ncl").write_text("""import "record.json" as 'Json""")
            path = root / "views/readiness.md"
            page = views(root)[path]
            self.assertIn("None | pinned | Accepted | Passed in 1 min", page)
            self.assertIn("PLAN-01/review.ncl", page)
            self.assertLess(page.index("](#week-2)"), page.index("](#week-1)"))
            self.assertIn("expected scope", page)
            self.assertIn("unavailable | Unknown | Unknown", page)
            source.write_text("{ changed = true }")
            self.assertIn("pinned | Stale | Stale", views(root)[path])

    def test_draft_exercise_without_activities(self):
        self.plan["exercises"]["EX@LAB-03//EX-05"] = dict(implementation="draft")
        self.assertIn("EX@LAB-03//EX-05 activities unknown", design_gaps(self.plan, self.profiles)[2])

    def test_paper_question_and_partial_checkpoint(self):
        question = self.plan["quiz-questions"][0]
        check = next(c for c in self.plan["checks"] if c["id"].endswith("//recovery-demo"))

        def gaps():
            return [gap for gap in design_gaps(self.plan, self.profiles)[2] if "assessed tools" in gap]

        self.assertEqual(gaps(), [])
        question["operations"] = []
        check["operations"] = []
        self.assertEqual(gaps(), [f"{question['id']} assessed tools unknown", f"{check['id']} assessed tools unknown"])
        self.profiles[check["id"]] = ["Proposed", "Practice"]
        self.assertEqual(gaps(), [f"{question['id']} assessed tools unknown"])

    def test_software_needs_are_independent_of_level_tools(self):
        self.plan["activities"][0].pop("exercise")
        _, _, activities, software = design_gaps(self.plan, self.profiles)
        self.assertEqual(activities, [])
        self.assertIn("Specify software needs for lab ACT@LAB-03//EX-01//baseline.", software)

    def test_build_never_implies_review_or_rehearsal(self):
        self.assertEqual(self.evaluate({})[:2], ("Unknown", "Unknown"))
        del self.record["review"]["decisions"]
        self.assertEqual(self.evaluate(self.record)[0], "Incomplete")
        self.record["review"]["revision"] = "old"
        self.assertEqual(self.evaluate(self.record)[0], "Stale")

    def test_missing_environment_evidence(self):
        for owner, key in ((self.record, "expected-environment"), (self.record["rehearsal"], "environment")):
            saved = owner.pop(key)
            self.assertEqual(self.evaluate(self.record)[1], "Incomplete")
            owner[key] = " "
            self.assertEqual(self.evaluate(self.record)[1], "Incomplete")
            owner[key] = saved

    def test_timed_walkthrough(self):
        self.assertEqual(self.evaluate(self.record), ("Accepted", "Passed in 97 min", []))
        for key, value in (("revision", "old"), ("build", "b" * 40), ("environment", "other")):
            run = deepcopy(self.record)
            run["rehearsal"][key] = value
            self.assertEqual(self.evaluate(run)[1], "Stale")
        for key, value in (("minutes", 101), ("minutes", True), ("minutes", 0), ("deviations", ["lost vote"]),
                           ("observations", {}), ("observer", ""), ("verdict", "failed")):
            run = deepcopy(self.record)
            run["rehearsal"][key] = value
            self.assertEqual(self.evaluate(run)[1], "Incomplete")

    def test_repeated_observations(self):
        run = self.record["rehearsal"]
        self.plan["activities"].append({"id": "repeat"})
        self.assertEqual(self.evaluate(self.record)[1], "Incomplete")
        run["observations"]["repeat"] = run["observations"]["ACT@LAB-03//EX-04//repair"]
        self.assertEqual(self.evaluate(self.record)[1], "Passed in 97 min")

    def test_unresolved_learning_links(self):
        with TemporaryDirectory() as folder:
            gaps = design_gaps(self.plan, {}, Path(folder))[1]
        self.assertTrue(any("Unresolved competency LVL@CMP:" in gap for gap in gaps))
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
