"""Check weekly pages and week numbers across reviews."""
from render.render_competencies import html, load_competencies, model
from render.render_scope import views
from render.render_tools import render as render_tools
from plans import CURRICULUM, load_plans

from .support import PlanTestCase


class PlanViewTests(PlanTestCase):
    def test_weekly_question_and_local_problems(self):
        plans = self.draft()
        pages = views(plans, self.root)
        self.assertIn("Which vote counts?", pages[self.records / self.draft_id / "README.md"])
        for week in ("03", "04", "07"):
            page = pages[self.records / f"PLAN-{week}/README.md"]
            plan = next(p for p in plans.values() if p["week"] == int(week))
            session = plan["lecture"]
            case = session.get("problem") or next(
                a["problem"] for a in session["activities"] if "problem" in a)
            self.assertEqual(case["kind"], "Problem")
            for view in (page, pages[CURRICULUM / "scope.md"]):
                self.assertIn(case["observed"], view)

    def test_weekly_sections_and_source_notice(self):
        plans = load_plans(self.root)
        pages = views(plans, self.root)
        for plan in plans.values():
            page = pages[self.records / plan["id"] / "README.md"]
            self.assertEqual(page.splitlines()[:5], [
                "<!--",
                "This file is generated. Do not edit it directly.",
                f"Edit design/plans/plan/{plan['id']}/plan.ncl or its imports instead.",
                "Regenerate with render_scope.py.",
                "-->",
            ])
            self.assertIn("## Overview\n", page)
            prior = [plans[key]["id"] for key in plan["requires"]]
            links = ", ".join(f"[{ref}](../{ref}/README.md)" for ref in prior)
            self.assertIn("Prerequisites — " + (links or "none") + "\n", page)
            for kind in ("lecture", "lab"):
                if kind in plan:
                    label = "Defense" if plan["key"] == "defense" else kind.title()
                    self.assertIn(f"## {label} · {plan[kind]['minutes']} min\n", page)
            self.assertNotIn("## Check · ", page)
            self.assertIn(f"# {plan['id']} · Week {plan['week']}", page)
            self.assertNotIn("Target Bloom level", page)
            self.assertIn(plan["outcomes"]["expected"]["scope"], page)
        setup = pages[self.records / "PLAN-01/README.md"]
        for detail in ("Lab 0 shares", "local retry", "with no points", "Docker", "Nix authoring",
                       "Did the tally start", "delivery/lab-lifecycle.md"):
            self.assertIn(detail, setup)

    def test_guidance_survives_an_incomplete_lab_schedule(self):
        plans = load_plans(self.root)
        plans["access"]["lab"]["instructor"] = {
            "materials": "Prepare accounts.", "assessment": "Record any hints."}
        page = views(plans, self.root)[self.records / "PLAN-05/README.md"]
        self.assertIn("## Instructor guide", page)
        self.assertIn("Prepare accounts.", page)
        self.assertIn("Record any hints.", page)
        self.assertIn("## Exercise checkpoints", page)

    def test_week_numbers_across_reviews(self):
        plans = self.draft()
        number = 7
        pages = views(plans, self.root)
        self.assertIn(f"| {number} | [PLAN-07](plan/PLAN-07/README.md)", pages[self.root / "README.md"])
        self.assertIn(f"[Week {number}](../../README.md)", pages[self.records / "PLAN-07/README.md"])
        self.assertIn("[PLAN-07](../PLAN-07/README.md)", pages[self.records / "PLAN-08/README.md"])
        self.assertIn(f"## Week {number}\n", pages[CURRICULUM / "scope.md"])
        data = load_competencies()
        db = model(plans, plans["count"], data)
        self.addCleanup(db.close)
        page = html(db, plans["count"])
        self.assertRegex(page, rf"""field\(["']pilot["']\)\.onclick\s*=\s*\(\)\s*=>\s*select\(["']{number}["']\)""")
        self.assertIn(f'id="CHECK@LAB-07//EX-03//replay-demo" data-week="{number}"', page)
        tools = render_tools(plans, data)
        self.assertIn(f"[W{number}](#tool-pgadmin)", tools)
