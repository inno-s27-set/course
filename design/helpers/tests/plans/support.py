"""Share validated plans while isolating test data and source edits."""
from copy import deepcopy
from functools import cache
from pathlib import Path
from shutil import copytree
from tempfile import TemporaryDirectory
import unittest

from plans import PLANS, load_plans


@cache
def _baseline():
    return load_plans()


def unchanged_plans():
    """Return a mutable copy. Use load_plans(self.root) for local source edits."""
    return deepcopy(_baseline())


class PlanTestCase(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name) / "design/plans"
        copytree(PLANS, self.root)
        for folder in ("assessment", "assumptions", "curriculum", "delivery"):
            (self.root.parent / folder).symlink_to(PLANS.parent / folder)
        (self.root.parent / "registry.ncl").symlink_to(PLANS.parent / "registry.ncl")
        (self.root.parent / "competencies").symlink_to(PLANS.parent / "competencies")
        (self.root.parent / "labs").symlink_to(PLANS.parent / "labs")
        (self.root.parent / "contracts.ncl").symlink_to(PLANS.parent / "contracts.ncl")
        (self.root.parent / "catalog-contracts.ncl").symlink_to(PLANS.parent / "catalog-contracts.ncl")
        (self.root.parent / "registry-ids.ncl").symlink_to(PLANS.parent / "registry-ids.ncl")
        (self.root.parents[1] / "lectures").symlink_to(PLANS.parents[1] / "lectures")
        (self.root.parents[1] / "wiki").symlink_to(PLANS.parents[1] / "wiki")
        (self.root.parents[1] / "labs").symlink_to(PLANS.parents[1] / "labs")
        self.records = self.root / "plan"
        self.next_week = len([folder for folder in self.records.iterdir()
                              if folder.is_dir() and folder.name.startswith("PLAN-")]) + 1
        self.draft_id = f"PLAN-{self.next_week:02}"

    def draft(self):
        folder = self.records / self.draft_id
        folder.mkdir()
        (folder / "plan.ncl").write_text('{ lecture.question = "Which vote counts?" }\n')
        return load_plans(self.root)
