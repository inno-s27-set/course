"""Check weekly implementation handoffs and the boundary between scope and evidence."""
from pathlib import Path
from shutil import copytree
from tempfile import TemporaryDirectory
import unittest

from plans import HELPERS, load_plans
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
            ("recover", 15, None), ("EX-001/compare", 35, "EX-001"), ("EX-001/repair", 50, "EX-001")])
        steps, caps = exercise_requirements(plan)["EX-001"]
        self.assertEqual(steps, ["EX-001/compare", "EX-001/repair"])
        self.assertEqual(set(caps), {f"EX-001/{key}" for key in ("lookup", "path", "restart", "replace", "retain")})
        page = render(plan)
        for cap in caps:
            self.assertEqual(page.count(cap), 1)
        for detail in ("one-shot", "(31, Ada)", "unavailable-storage", "poll 32", "empty spare", "staging"):
            self.assertIn(detail, page)
        self.assertIn("lacks an executable keyed lookup", page)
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

    def test_staging_controls_and_draft_gaps(self):
        plan = self.plans["staging"]
        page = render(plan)
        for detail in ("loopback", "missing-ID", "assigned IP", "distinct events", "upstream", "tunnel"):
            self.assertIn(detail, page)
        gaps = specification_gaps(plan)
        self.assertIn("EX-002 lacks a lab implementation.", gaps)
        self.assertIn("Specify the lecture activities and their software needs.", gaps)

    def test_partial_week(self):
        plan = self.plans["setup"].copy()
        plan.pop("activities", None)
        plan.pop("checks", None)
        page = render(plan)
        self.assertIn("Schedule lab activities", page)
        self.assertIn("No exercises scheduled", page)
        self.assertIn("pinned shell", page)

    def test_determinism_and_drift(self):
        with TemporaryDirectory() as directory:
            root = Path(directory) / "design"
            copytree(HELPERS.parent / "plans", root / "plans")
            (root / "registry.ncl").symlink_to(HELPERS.parent / "registry.ncl")
            (root / "contracts.ncl").symlink_to(HELPERS.parent / "contracts.ncl")
            (root.parent / "lectures").symlink_to(HELPERS.parents[1] / "lectures")
            (root.parent / "labs").symlink_to(HELPERS.parents[1] / "labs")
            for path in HELPERS.parent.iterdir():
                if path.name != "plans" and path.is_dir():
                    (root / path.name).symlink_to(path)
            generate(root)
            pages = {p: p.read_bytes() for p in (root / "plans/plan").glob("*/brief.md")}
            for page in pages.values():
                self.assertNotIn(b"SV-", page)
                self.assertNotIn(b"CAP-", page)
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
