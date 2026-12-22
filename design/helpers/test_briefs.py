"""Check weekly implementation handoffs and the boundary between scope and evidence."""
from pathlib import Path
from shutil import copytree
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from plans import HELPERS, load_plans, load_variant
from render_briefs import exercise_requirements, generate, render, specification_gaps
from render_competencies import load_competencies
from render_tools import coverage, inventory


class BriefTests(unittest.TestCase):
    def setUp(self):
        self.plans = load_plans()
        self.plan = self.plans["count"]

    def test_persistence_and_counting_pilots(self):
        plan = self.plans["persistence"]
        self.assertEqual([(step["id"], step["minutes"], step.get("exercise"))
                          for step in plan["activities"]], [
            ("recover", 15, None), ("compare", 35, "EX-001"), ("repair", 50, "EX-001")])
        self.assertEqual(exercise_requirements(plan), {
            "EX-001": (["compare", "repair"], ["CAP-001", "CAP-002", "CAP-003", "CAP-004", "CAP-005"])})
        page = render(plan)
        self.assertEqual(page.count("[EX-001 ·"), 1)
        for number in range(1, 6):
            self.assertEqual(page.count(f"[CAP-{number:03} ·"), 1)
        for scenario in ("resume", "restart", "replace", "unavailable", "correct", "retain", "fresh-volume"):
            self.assertIn(f"### {scenario} ·", page)
        self.assertIn("lacks the executable CAP-001 lookup", page)
        self.assertIn("**unavailable**", page)
        self.assertNotIn("CAP-015", page)
        self.assertIn("EX-006/rows", render(self.plan))
        data = load_competencies()
        uses, unknown = coverage(plan, data["checks"]["persistence"], inventory())
        self.assertFalse(unknown)
        self.assertEqual({u.tool for u in uses if u.category == "Practised"}, {"TOOL-012", "TOOL-016"})
        self.assertFalse(any(u.operation == "OP-001" or u.tool in ("TOOL-001", "TOOL-005") for u in uses))
        counts, _ = coverage(self.plan, data["pilot"], inventory())
        self.assertTrue(any(u.operation == "OP-001" and u.category == "Practised" for u in counts))

    def test_scheduled_lab_only(self):
        self.plan["lecture"]["activities"][0]["exercise"] = "EX-002"
        self.plan["checks"][0]["exercise"] = "EX-004"
        self.plan["candidates"] = ["EX-001"]
        requirements = exercise_requirements(self.plan)
        self.assertEqual(set(requirements), {"EX-006", "EX-013", "EX-014"})
        self.assertEqual(requirements["EX-006"][0], ["EX-006/inspect", "EX-006/join", "EX-006/page"])
        page = render(self.plan)
        for excluded in ("CAP-", "SV-", "EX-007", "EX-012", "EX-004", "EX-001"):
            self.assertNotIn(excluded, page)
        self.assertEqual(page.count("EX-006/rows"), 1)
        for ident in ("keys", "EX-013/predict", "api-filter", "report"):
            self.assertIn(ident, page)
        self.assertIn("Capability support remains unverified", page)

    def test_scenarios_and_evidence_boundary(self):
        self.plan = self.plans["persistence"]
        variant = load_variant("SV-003")
        self.assertFalse(specification_gaps(self.plan, variant, exercise_requirements(self.plan)))
        variant["implementation"] = {"status": "available", "revision": "https://example.org/revision"}
        with patch("render_briefs.load_variant", return_value=variant):
            page = render(self.plan)
            self.assertIn("Capability support remains unverified", page)
            self.assertIn("[Tested revision](https://example.org/revision)", page)
            for ident in variant["states"]:
                self.assertIn(f"**{ident}**", page)
            for ident in variant["transitions"]:
                self.assertIn(f"### {ident} ·", page)
            for result in variant["observations"].values():
                self.assertIn(result, page)
            variant["transitions"]["unused"] = variant["transitions"]["resume"]
            with self.assertRaisesRegex(ValueError, "Unscheduled transition"):
                render(self.plan)

    def test_orphan_observations(self):
        self.plan = self.plans["persistence"]
        variant = load_variant("SV-003")
        variant["observations"]["ghost"] = "Never observed"
        variant["capability_observations"]["CAP-001"] = ["ghost"]
        with patch("render_briefs.load_variant", return_value=variant):
            with self.assertRaisesRegex(ValueError, "Unused observations"):
                render(self.plan)
        partial = load_variant("SV-001")
        partial["capability_observations"] = {"CAP-001": ["missing"]}
        with patch("render_briefs.load_variant", return_value=partial):
            with self.assertRaisesRegex(ValueError, "Missing software transitions"):
                render(self.plans["setup"])

    def test_partial_week(self):
        plan = self.plans["setup"].copy()
        plan.pop("activities", None)
        plan.pop("checks", None)
        page = render(plan)
        self.assertIn("Schedule lab activities", page)
        self.assertIn("No exercise capabilities assigned", page)
        self.assertNotIn("CAP-015", page)

    def test_dangling_links(self):
        self.plan = self.plans["persistence"]
        with TemporaryDirectory() as directory:
            root = Path(directory)
            copytree(HELPERS.parent / "exercises", root / "exercises")
            (root / "capabilities").symlink_to(HELPERS.parent / "capabilities")
            path = root / "exercises/ex/EX-001.toml"
            source = path.read_text()
            for broken in (source.replace("CAP-001", "CAP-999"),
                           source.replace("CAP-001.md", "CAP-002.md")):
                path.write_text(broken)
                with self.assertRaisesRegex(ValueError, "Invalid CAP"):
                    exercise_requirements(self.plan, root)
        self.plan["activities"][0]["exercise"] = "EX-999"
        with self.assertRaisesRegex(ValueError, "Invalid EX"):
            exercise_requirements(self.plan)

    def test_determinism_and_drift(self):
        with TemporaryDirectory() as directory:
            root = Path(directory) / "design"
            copytree(HELPERS.parent / "plans", root / "plans")
            for path in HELPERS.parent.iterdir():
                if path.name not in ("software-variants", "plans") and path.is_dir():
                    (root / path.name).symlink_to(path)
            copytree(HELPERS.parent / "software-variants/sv", root / "software-variants/sv")
            folder = root / "software-variants/briefs"
            generate(root)
            pages = {p: p.read_bytes() for p in [*folder.glob("*.md"), *(root / "plans/plan").glob("*/brief.md")]}
            self.assertEqual(len(pages), len(self.plans))
            generate(root)
            self.assertEqual(pages, {p: p.read_bytes() for p in pages})
            generate(root, check=True)
            page = root / "plans/plan/PLAN-007/brief.md"
            page.write_text("stale")
            with self.assertRaisesRegex(SystemExit, "brief.md"):
                generate(root, check=True)
            self.assertEqual(page.read_text(), "stale")


if __name__ == "__main__":
    unittest.main()
