"""Check plan structure, ordering and session budgets."""
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from competency_model import load_competencies, model
from render.render_scope import views
from plans import check_sources, load_plans

from .support import PlanTestCase, fresh_checkout, unchanged_plans


class CheckoutTests(unittest.TestCase):
    def test_nested_and_sequential_checkouts_isolate_edits(self):
        source = Path("plan/PLAN-01/plan.ncl")
        with fresh_checkout() as outer:
            original = (outer / source).read_text()
            (outer / source).write_text("edited")
            with fresh_checkout() as nested:
                self.assertNotEqual(nested, outer)
                self.assertEqual((nested / source).read_text(), original)
                (nested / source).unlink()
            self.assertFalse(nested.exists())
            self.assertEqual((outer / source).read_text(), "edited")
        with fresh_checkout() as clean:
            self.assertEqual(clean, outer)
            self.assertEqual((clean / source).read_text(), original)


class PublicSessionTests(unittest.TestCase):
    def test_summary_requires_scope_and_budget_without_private_labs(self):
        with TemporaryDirectory() as directory:
            course = Path(directory)
            source = course / "lectures/lecture-01/session.ncl"
            source.parent.mkdir(parents=True)
            root = course / "design/plans"
            source.write_text('{ minutes = 90, focus = "Predict the result" }')
            root.joinpath("plan/PLAN-01").mkdir(parents=True)
            with self.assertRaisesRegex(ValueError, "Missing labs checkout"):
                check_sources(root)
            for record, error in (('{ minutes = 90 }', "focus"),
                                  ('{ minutes = 0, focus = "Predict" }', "budget"),
                                  ('{ minutes = 90, focus = "Predict", activities = [] }', "activity minutes")):
                source.write_text(record)
                with self.assertRaisesRegex(ValueError, error):
                    check_sources(root)


class PlanValidationTests(PlanTestCase):
    share_draft_path = True

    def test_unchanged_plans_isolate_nested_mutations_and_source_edits(self):
        plans = unchanged_plans()
        question = plans["count"]["lecture"].pop("question")
        path = self.records / "PLAN-02/plan.ncl"
        path.unlink()
        with self.assertRaisesRegex(ValueError, "Missing PLAN-02/plan.ncl"):
            load_plans(self.root)
        self.assertEqual(unchanged_plans()["count"]["lecture"]["question"], question)

    def test_legacy_plan_keys_and_optional_fields_are_rejected(self):
        path = self.records / "PLAN-01/plan.ncl"
        for field in ('key = "old_key"', 'staff_tools = []', 'lecture.mentioned_tools = []'):
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, "PLAN-01"):
                path.write_text('{ ' + field + ' }')
                load_plans(self.root)

    def test_retired_fields_are_rejected(self):
        path = self.records / "PLAN-01/plan.ncl"
        for field in ("title", "notes", "swp", "level", "limit", "question", "materials", "background",
                      "instructions", "help", "support-notes", "assessment-notes", "staff-tools"):
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, "PLAN-01"):
                path.write_text("{ " + field + ' = "old" }')
                load_plans(self.root)

    def test_quiz_matches_administration_week(self):
        path = self.records / "PLAN-02/plan.ncl"
        path.write_text(path.read_text().replace("QUIZ-02", "QUIZ-01"))
        with self.assertRaisesRegex(ValueError, "PLAN-02 expects QUIZ-02"):
            load_plans(self.root)

    def test_draft_fixture_isolates_nested_mutations(self):
        plans = self.unchanged_draft()
        question = plans[self.draft_id]["lecture"].pop("question")
        plans["count"]["exercises"].clear()
        fresh = self.unchanged_draft()
        self.assertEqual(fresh[self.draft_id]["lecture"]["question"], question)
        self.assertTrue(fresh["count"]["exercises"])

    def test_partial_draft(self):
        plans = self.unchanged_draft()
        pages = views(plans, self.root)
        self.assertIn("Which vote counts?", pages[self.records / self.draft_id / "README.md"])
        self.assertIn("README.md) | draft | — | —", pages[self.root / "README.md"])
        self.assertIn("Which vote counts?", pages[self.root.parent / "views/schedule.md"])
        db = model(plans, plans["count"], load_competencies())
        self.addCleanup(db.close)
        self.assertTrue(any("Which vote counts?" in title + body
                            for title, body in db.execute("SELECT title,body FROM item WHERE kind='Draft'")))

    def test_invalid_week_directories(self):
        folder = self.records / "PLAN-03"
        for name, reason in [("PLAN-003", "Invalid plan ID"), ("PLAN-99", "Expected PLAN-03")]:
            with self.subTest(name=name):
                folder.rename(self.records / name)
                with self.assertRaisesRegex(ValueError, reason):
                    load_plans(self.root)
                (self.records / name).rename(folder)
        (folder / "plan.ncl").unlink()
        with self.assertRaisesRegex(ValueError, "Missing PLAN-03/plan.ncl"):
            load_plans(self.root)

    def test_plan_contract_reports_source_for_invalid_session(self):
        path = self.records / "PLAN-01/plan.ncl"
        path.write_text('{ lecture = 90 }')
        with self.assertRaisesRegex(ValueError, r"PLAN-01/plan\.ncl:"):
            load_plans(self.root)

    def test_forward_prerequisite(self):
        path = self.records / "PLAN-01/plan.ncl"
        path.write_text(path.read_text().replace("requires = []", 'requires = ["count"]'))
        with self.assertRaisesRegex(ValueError, "earlier plans"):
            load_plans(self.root)

    def test_session_budgets(self):
        loaded = self.unchanged_draft()
        for kind in ("lecture", "lab"):
            plans = deepcopy(loaded)
            session = plans[self.draft_id][kind] = {"minutes": 20, "tasks": [[20, "Predict"]]}
            plans[self.draft_id]["lecture"]["focus"] = "Predict"
            plans[self.draft_id]["outcomes"] = {"expected": {"scope": "Predict"}}
            page = views(plans, self.root)[self.records / self.draft_id / "README.md"]
            self.assertIn("20 min — Predict", page)
            session["minutes"] = 15
            with self.assertRaisesRegex(ValueError, kind + " minutes"):
                views(plans, self.root)
