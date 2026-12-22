"""Test weekly review coverage using synthetic evidence, never a live build."""
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from plans import HELPERS, load_plans, load_variant
from render_briefs import exercise_requirements
from render_competencies import load_competencies
from render_readiness import design_gaps, evidence, input_revision, render


class ReadinessTests(unittest.TestCase):
    def setUp(self):
        self.plan = load_plans()["persistence"]
        self.variant = load_variant("SV-003")
        self.profiles = load_competencies()["checks"]["persistence"]
        self.requirements = exercise_requirements(self.plan)
        self.variant["implementation"] = {"status": "available", "build": "a" * 40,
                                          "environment": "laptop-and-staging-v1"}
        self.record = {
            "review": {"reviewer": "Instructor", "revision": "current", "verdict": "accepted",
                       "decisions": "Prediction precedes help", "evidence": "Control distinguishes absence"},
            "rehearsal": {"revision": "current", "build": "a" * 40, "environment": "laptop-and-staging-v1",
                          "observer": "Tester", "minutes": 97, "deviations": [], "verdict": "passed",
                          "capabilities": {cap: "provided" for cap in self.variant["capability_observations"]},
                          "observations": {key: {ref: "Synthetic measurement" for ref in scenario["observe"]}
                                           for key, scenario in self.variant["transitions"].items()}},
        }

    def evaluate(self, record):
        return evidence(self.plan, self.variant, self.requirements, "current", record)

    def test_summary_and_pilot_comparison(self):
        page = render()
        self.assertEqual(page.count("](#week-"), len(load_plans()))
        self.assertIn("| [1](#week-1) | Complete | Gaps | Gaps | Gaps |", page)
        self.assertIn("| [3](#week-3) | Complete | Complete | Complete | Complete |", page)
        self.assertIn("| [7](#week-7) | Complete | Complete | Gaps | Complete |", page)
        self.assertIn("staff_tools unknown", page)
        self.assertIn("Reviewed absence", page)
        self.assertIn("Inapplicable to the defense", page)

    def test_unknown_tools_and_incomplete_coverage(self):
        del self.plan["operation_tools"]["OP-012"]
        del self.variant["capability_observations"]["CAP-001"]
        _, _, activities, software = design_gaps(self.plan, self.variant, self.requirements, self.profiles)
        self.assertIn("recover lacks tool for OP-012", activities)
        self.assertIn("Map CAP-001 to observable acceptance criteria.", software)
        self.variant["states"]["orphan"] = {"faults": []}
        with self.assertRaisesRegex(ValueError, "Unused states"):
            design_gaps(self.plan, self.variant, self.requirements, self.profiles)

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
        self.record["rehearsal"]["capabilities"]["CAP-001"] = "missing"
        self.assertEqual(self.evaluate(self.record)[1], "Incomplete")

    def test_repeated_observations_and_absent_capabilities(self):
        run = self.record["rehearsal"]
        self.variant["transitions"]["repeat"] = self.variant["transitions"]["retain"]
        self.assertEqual(self.evaluate(self.record)[1], "Incomplete")
        run["observations"]["repeat"] = run["observations"]["retain"]
        self.assertEqual(self.evaluate(self.record)[1], "Passed in 97 min")
        self.requirements.clear()
        del run["capabilities"]
        self.assertEqual(self.evaluate(self.record)[1], "Incomplete")
        run["capabilities"] = {}
        self.assertEqual(self.evaluate(self.record)[1], "Passed in 97 min")

    def test_unresolved_learning_links(self):
        self.plan["outcomes"][0]["targets"] = ["CMP-999"]
        gaps = design_gaps(self.plan, self.variant, self.requirements, {})[1]
        self.assertTrue(any("CMP-999" in gap for gap in gaps))
        self.assertTrue(any("../curriculum/competencies.toml" in gap for gap in gaps))

    def test_input_revision_tracks_authored_sources(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            paths = ["plans/plan/PLAN-003/plan.toml", "software-variants/sv/SV-003.md", "exercises/ex/EX-001.toml"]
            paths.extend(f"capabilities/cap/{ref}.md" for ref in self.variant["capability_observations"])
            for path in paths:
                (root / path).parent.mkdir(parents=True, exist_ok=True)
                (root / path).write_bytes((HELPERS.parent / path).read_bytes())
            previous = input_revision(self.plan, self.variant, self.requirements, self.profiles, {}, root)
            self.profiles["mount-demo"] = ["Agreed", "Sample"]
            changed = input_revision(self.plan, self.variant, self.requirements, self.profiles, {}, root)
            self.assertNotEqual(previous, changed)
            previous = changed
            for path in paths:
                (root / path).write_text("changed")
                current = input_revision(self.plan, self.variant, self.requirements, self.profiles, {}, root)
                self.assertNotEqual(previous, current)
                previous = current


if __name__ == "__main__":
    unittest.main()
