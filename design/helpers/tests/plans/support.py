"""Share validated plans while isolating test data and source edits."""
import atexit
from contextlib import contextmanager
from copy import deepcopy
from functools import cache
from os import getpid
from pathlib import Path
from shutil import copytree, rmtree
from tempfile import TemporaryDirectory, mkdtemp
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
def _workspace(pid):
    # A forked worker must reserve its own path even if the parent warmed the cache.
    directory = Path(mkdtemp())

    @atexit.register
    def cleanup():
        if getpid() == pid:
            rmtree(directory)

    return directory


@contextmanager
def fresh_checkout(name="weeks"):
    # Reserve the path atomically. Rebuild files so only fingerprinted exports survive.
    directory = _workspace(getpid()) / name
    try:
        directory.mkdir()
    except FileExistsError:
        # A nested draft load must never read or remove the caller's edited files.
        with TemporaryDirectory() as private:
            yield _checkout(private)
    else:
        try:
            yield _checkout(directory)
        finally:
            rmtree(directory)


@cache
def _draft_baseline(draft_id):
    with fresh_checkout() as root:
        write_draft(root / "plan" / draft_id)
        return load_plans(root)


class PlanTestCase(unittest.TestCase):
    share_draft_path = False

    def setUp(self):
        checkout = fresh_checkout() if self.share_draft_path else fresh_checkout(type(self).__name__)
        self.root = self.enterContext(checkout)
        self.records = self.root / "plan"
        self.next_week = len([folder for folder in self.records.iterdir()
                              if folder.is_dir() and folder.name.startswith("PLAN-")]) + 1
        self.draft_id = f"PLAN-{self.next_week:02}"

    def unchanged_draft(self):
        """Return independent plans with the standard draft, ignoring local edits."""
        return deepcopy(_draft_baseline(self.draft_id))
