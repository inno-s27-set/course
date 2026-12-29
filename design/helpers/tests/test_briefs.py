"""Check weekly implementation handoffs and the boundary between scope and evidence."""
from copy import deepcopy
from pathlib import Path
from shutil import copytree
from tempfile import TemporaryDirectory
import unittest

from plans import HELPERS, load_plans
from render.render_briefs import exercise_requirements, generate, render, specification_gaps
from render.render_competencies import load_competencies
from render.render_tools import coverage, inventory


class BriefTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._plans = load_plans()

    def setUp(self):
        self.plans = deepcopy(self._plans)
        self.plan = self.plans["count"]

    def test_persistence_and_counting_pilots(self):
        plan = self.plans["persistence"]
        self.assertEqual([(step["id"], step["minutes"], step.get("exercise"))
                          for step in plan["activities"]], [
            ("ACT@LAB-03//EX-01//baseline", 5, "EX@LAB-03//EX-01"),
            ("ACT@LAB-03//EX-02//recover", 10, "EX@LAB-03//EX-02"),
            ("ACT@LAB-03//EX-03//compare", 35, "EX@LAB-03//EX-03"),
            ("ACT@LAB-03//EX-04//repair", 50, "EX@LAB-03//EX-04")])
        requirements = exercise_requirements(plan)
        steps, caps = requirements["EX@LAB-03//EX-03"]
        self.assertEqual(steps, ["ACT@LAB-03//EX-03//compare"])
        self.assertEqual(set(caps), {f"CAP@LAB-03//EX-03//{key}" for key in ("lookup", "restart", "replace")})
        self.assertIn("CAP@LAB-03//EX-04//retain", requirements["EX@LAB-03//EX-04"][1])
        page = render(plan)
        self.assertIn("(../../../../wiki/containers/storage.md#named-volume)", page)
        for key in ("restart-preserves-writable-layer", "replacement-reuses-mounted-data"):
            self.assertIn(f"(../../../../wiki/containers/storage.md#{key})", page)
        for cap in caps:
            self.assertEqual(page.count(cap), 1)
        for detail in ("one-shot", "(31, Ada)", "unavailable-storage", "poll 32", "empty spare", "staging"):
            self.assertIn(detail, page)
        self.assertIn("Restore the recovery fixture with PostgreSQL running", page)
        self.assertIn("empty project-local `records` volume", page)
        self.assertNotIn("lacks an executable keyed lookup", page)
        self.assertIn("CAP@LAB-07//EX-02//rows", render(self.plan))
        data = load_competencies()
        uses, unknown = coverage(plan, data["checks"]["persistence"], inventory())
        self.assertFalse(unknown)
        self.assertEqual({u.tool for u in uses if u.category == "Practised"}, {"TOOL@TOPIC:containers/storage//docker-compose", "TOOL@TOPIC:networking//curl"})
        self.assertFalse(any(u.tool in ("TOOL@TOPIC:database//psql", "TOOL@TOPIC:database//pgadmin") for u in uses))
        counts, _ = coverage(self.plan, data["pilot"], inventory())
        self.assertTrue(any(u.tool == "TOOL@TOPIC:database//psql" and u.category == "Practised" for u in counts))

    def test_scheduled_lab_only(self):
        self.plan["lecture"]["activities"][0]["exercise"] = "EX@LAB-04//EX-02"
        self.plan["checks"][0]["exercise"] = "EX@LAB-07//EX-96"
        self.plan["candidates"] = ["EX@LAB-03//EX-03"]
        requirements = exercise_requirements(self.plan)
        self.assertEqual(set(requirements), {"EX@LAB-07//EX-01", "EX@LAB-07//EX-02", "EX@LAB-07//EX-03", "EX@LAB-07//EX-04"})
        self.assertEqual(requirements["EX@LAB-07//EX-02"][0], ["ACT@LAB-07//EX-02//inspect", "ACT@LAB-07//EX-02//join", "ACT@LAB-07//EX-02//page"])
        page = render(self.plan)
        for excluded in ("CAP-", "SV-", "EX@LAB-07//EX-97", "EX@LAB-07//EX-98", "EX@LAB-07//EX-96", "EX@LAB-03//EX-03"):
            self.assertNotIn(excluded, page)
        self.assertEqual(page.count("CAP@LAB-07//EX-02//rows"), 1)
        for ident in ("keys", "ACT@LAB-07//EX-03//predict"):
            self.assertIn(ident, page)
        self.assertNotIn("api-filter", page)
        self.assertIn("Capability support remains unverified", page)

    def test_staging_controls_and_draft_gaps(self):
        plan = self.plans["staging"]
        page = render(plan)
        self.assertEqual(page.count("(../../../../wiki/networking.md#loopback-only-publication)"), 2)
        for detail in ("loopback", "missing-ID", "assigned IP", "distinct events", "upstream", "tunnel"):
            self.assertIn(detail, page)
        gaps = specification_gaps(plan)
        self.assertIn("EX@LAB-04//EX-02 lacks a lab implementation.", gaps)
        self.assertIn("Specify the lecture activities and their software needs.", gaps)

    def test_draft_setup_links_resolve_from_brief(self):
        page = render(self.plans["workshop"])
        for anchor in ("prepare-the-copies", "run-the-cases", "match-a-request", "compare-repairs"):
            self.assertIn(f"(../../../../labs/lab-10/lab/setup.md#{anchor})", page)

    def test_partial_week(self):
        plan = self.plans["setup"].copy()
        plan.pop("activities", None)
        plan.pop("checks", None)
        page = render(plan)
        self.assertIn("Define activities for the scheduled exercises.", page)
        self.assertIn("EX@LAB-01//EX-01", page)
        self.assertIn("locked shell with LAB_PYTHON", page)

    def test_determinism_and_drift(self):
        with TemporaryDirectory() as directory:
            root = Path(directory) / "design"
            copytree(HELPERS.parent / "plans", root / "plans")
            (root / "registry.ncl").symlink_to(HELPERS.parent / "registry.ncl")
            (root / "contracts.ncl").symlink_to(HELPERS.parent / "contracts.ncl")
            (root / "registry-ids.ncl").symlink_to(HELPERS.parent / "registry-ids.ncl")
            (root.parent / "lectures").symlink_to(HELPERS.parents[1] / "lectures")
            (root.parent / "wiki").symlink_to(HELPERS.parents[1] / "wiki")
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
            page = root / "plans/plan/PLAN-07/brief.md"
            page.write_text("stale")
            with self.assertRaisesRegex(SystemExit, "brief.md"):
                generate(root, check=True)
            self.assertEqual(page.read_text(), "stale")


if __name__ == "__main__":
    unittest.main()
