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


def _checkout(directory):
    root = Path(directory) / "design/plans"
    copytree(PLANS, root)
    for name in ("assessment", "assumptions", "curriculum", "delivery", "registry.ncl",
                 "competencies", "labs", "contracts.ncl", "catalog-contracts.ncl", "registry-ids.ncl"):
        (root.parent / name).symlink_to(PLANS.parent / name)
    for name in ("lectures", "wiki", "labs"):
        (root.parents[1] / name).symlink_to(PLANS.parents[1] / name)
    return root


def write_draft(folder):
    folder.mkdir()
    (folder / "plan.ncl").write_text('{ lecture.question = "Which vote counts?" }\n')


@cache
def _draft_baseline(draft_id):
    # Never seed the shared fixture from a test's editable checkout.
    with TemporaryDirectory() as directory:
        root = _checkout(directory)
        write_draft(root / "plan" / draft_id)
        return load_plans(root)


class PlanTestCase(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = _checkout(directory.name)
        self.records = self.root / "plan"
        self.next_week = len([folder for folder in self.records.iterdir()
                              if folder.is_dir() and folder.name.startswith("PLAN-")]) + 1
        self.draft_id = f"PLAN-{self.next_week:02}"

    def unchanged_draft(self):
        """Return independent plans with the standard draft, ignoring local edits."""
        return deepcopy(_draft_baseline(self.draft_id))
