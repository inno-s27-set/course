"""Exercise the register from editable TOML through the generated reviews."""
import json
from pathlib import Path
from shutil import copytree
from tempfile import TemporaryDirectory
import unittest

from render_competencies import html, load_competencies, model
from render_scope import views
from render_tools import render as render_tools
from week_plans import CURRICULUM, WEEKS, load_weeks


class WeekTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name) / "weeks"
        copytree(WEEKS, self.root)
        self.order = [plan["id"] for plan in load_weeks(self.root).values()]

    def schedule(self, order):
        (self.root / "schedule.toml").write_text("order = " + json.dumps(order))
        return load_weeks(self.root)

    def draft(self):
        folder = self.root / "WEEK-99"
        folder.mkdir()
        (folder / "plan.toml").write_text('title = "Voting"\nproblem = "Which vote counts?"\n')
        return self.schedule([*self.order, folder.name])

    def test_partial_draft(self):
        weeks = self.draft()
        pages = views(weeks, self.root)
        self.assertIn("Which vote counts?", pages[self.root / "WEEK-99/README.md"])
        self.assertIn("Voting | draft | — | —", pages[self.root / "README.md"])
        self.assertIn("Which vote counts?", pages[CURRICULUM / "scope.md"])
        db = model(weeks, weeks["count"], load_competencies())
        self.addCleanup(db.close)
        self.assertIn("Which vote counts?", html(db, weeks["count"]))

    def test_reorder(self):
        self.draft()
        order = self.order.copy()
        order.insert(order.index("WEEK-07"), "WEEK-99")
        weeks = self.schedule(order)
        number = order.index("WEEK-07") + 1
        pages = views(weeks, self.root)
        self.assertIn(f"| {number} | [WEEK-07](WEEK-07/README.md)", pages[self.root / "README.md"])
        self.assertIn(f"[Week {number}](../README.md)", pages[self.root / "WEEK-07/README.md"])
        self.assertIn("[WEEK-07](../WEEK-07/README.md)", pages[self.root / "WEEK-08/README.md"])
        self.assertIn(f"## Week {number} — " + weeks["count"]["title"], pages[CURRICULUM / "scope.md"])
        data = load_competencies()
        db = model(weeks, weeks["count"], data)
        self.addCleanup(db.close)
        page = html(db, weeks["count"])
        self.assertIn(f"field('pilot').onclick=()=>select('{number}')", page)
        self.assertIn(f'id="W7-03" data-week="{number}"', page)
        tools = render_tools(weeks, weeks["count"], data["pilot"])
        self.assertIn(f"[W{number}](#tool-005)", tools)

    def test_invalid_schedule(self):
        for order, reason in [([*self.order, self.order[0]], "Duplicate"),
                              ([*self.order, "WEEK-98"], "Unknown"),
                              (self.order[::-1], "earlier weeks")]:
            with self.subTest(reason=reason), self.assertRaisesRegex(ValueError, reason):
                self.schedule(order)

    def test_session_budgets(self):
        self.draft()
        for kind in ("lecture", "lab"):
            weeks = load_weeks(self.root)
            session = weeks["WEEK-99"][kind] = {"minutes": 20, "tasks": [[20, "Predict"]]}
            page = views(weeks, self.root)[self.root / "WEEK-99/README.md"]
            self.assertIn("20 min — Predict", page)
            session["minutes"] = 15
            with self.assertRaisesRegex(ValueError, kind + " minutes"):
                views(weeks, self.root)


if __name__ == "__main__":
    unittest.main()
