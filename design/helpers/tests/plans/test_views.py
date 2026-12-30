"""Check weekly pages and week numbers across reviews."""
from render.render_competencies import html, load_competencies, model
from render.render_scope import schedule, views
from render.render_tools import render as render_tools
from plans import CURRICULUM, heading_anchor, scheduled

from .support import PlanTestCase, unchanged_plans


class PlanViewTests(PlanTestCase):
    def test_schedule_matches_all_weeks(self):
        plans = unchanged_plans()
        pages = views(plans, self.root)
        page = pages[self.root.parent / "views/schedule.md"]
        self.assertIn("[Lab 0 checklist]", page)
        rows = [line for line in page.splitlines() if line.startswith("| [Week ")]
        self.assertEqual(len(rows), 11)
        for number, (plan, row) in enumerate(zip(plans.values(), rows, strict=True), 1):
            folder = f"../plans/plan/{plan['id']}"
            week, problem, lecture, lab, outcome, checks, prior = row[2:-2].split(" | ")
            self.assertTrue(week.startswith(f"[Week {number}]({folder}/README.md) · {plan['status']}"))
            self.assertIn(f"({folder}/brief.md)", week)
            self.assertNotEqual(problem, "Undecided")
            self.assertIn(plan["outcomes"]["expected"]["scope"].splitlines()[0], outcome)
            self.assertIn(f"({folder}/evidence.md)", outcome)
            self.assertIn(f"({folder}/README.md#key-checks)", checks)
            dependencies = [plans[key] for key in plan["requires"]]
            self.assertEqual(prior, ", ".join(
                f"[Week {p['week']}](../plans/plan/{p['id']}/README.md)" for p in dependencies
            ) or "None")
            activities = pages[self.records / plan["id"] / "activities.md"]
            for kind, cell in (("lecture", lecture), ("lab", lab)):
                if kind not in plan:
                    self.assertEqual(cell, "—")
                    continue
                label = "Defense" if number == 11 else kind.title()
                minutes = plan[kind]["minutes"]
                heading = f"{label} activities · {minutes} minutes"
                self.assertIn(f"### {heading}", activities)
                self.assertIn(f"[{label} · {minutes} min]({folder}/activities.md#{heading_anchor(heading)})", cell)
            for exercise in plan["exercises"].values():
                self.assertIn(exercise["title"], lab)
            if "quiz" in plan:
                self.assertIn(plan["quiz"], checks)
            if number == 11:
                self.assertIn("Individual defense", checks)
            elif plan.get("checks"):
                self.assertIn(f"{len(plan['checks'])} lab check", checks)
            else:
                self.assertIn("No lab checks mapped yet", checks)

    def test_changed_lecture_reaches_schedule_and_week(self):
        plans = unchanged_plans()
        lecture = plans["setup"]["lecture"]
        before = schedule(plans)
        original = lecture["question"]
        self.assertIn(original, before)
        lecture["question"] = "Did the second vote replace the first?"
        pages = views(plans, self.root)
        for path in (self.root.parent / "views/schedule.md", self.records / "PLAN-01/README.md",
                     self.records / "PLAN-01/activities.md"):
            self.assertIn(lecture["question"], pages[path])
            self.assertNotIn(original, pages[path])

    def test_weekly_question_and_local_problems(self):
        plans = self.unchanged_draft()
        pages = views(plans, self.root)
        self.assertIn("Which vote counts?", pages[self.records / self.draft_id / "README.md"])
        draft = pages[self.root.parent / "views/schedule.md"].splitlines()[-1]
        for detail in (self.draft_id, "draft", "Which vote counts?", "Undecided", "Scope undecided.",
                       "No lab checks mapped yet"):
            self.assertIn(detail, draft)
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
        plans = unchanged_plans()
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
        for detail in ("Lab 0", "Docker", "Nix authoring", "Did the tally start"):
            self.assertIn(detail, setup)
        for week in range(1, 11):
            page = pages[self.records / f"PLAN-{week:02}/README.md"]
            self.assertIn(f"[Private TA guide](../../../../labs/lab-{week:02}/TA.md)", page)

    def test_draft_schedule_keeps_checkpoints(self):
        plans = unchanged_plans()
        page = views(plans, self.root)[self.records / "PLAN-05/activities.md"]
        self.assertIn("## Exercise checkpoints", page)

    def test_weekly_navigation_and_check_identity(self):
        plans = unchanged_plans()
        pages = views(plans, self.root)
        for plan in plans.values():
            folder = self.records / plan["id"]
            overview, activities, evidence = (pages[folder / name] for name in
                                               ("README.md", "activities.md", "evidence.md"))
            for page in (activities, evidence):
                self.assertIn("(README.md)", page)
                self.assertIn("(brief.md)", page)
            self.assertIn("(activities.md#activity-schedule)", overview)
            self.assertIn("(evidence.md#weekly-intent-and-evidence)", overview)
            self.assertNotIn("## Weekly intent and evidence", overview)
            for filename, detail in (("activities.md", activities), ("evidence.md", evidence)):
                for heading in detail.splitlines():
                    if heading.startswith("## "):
                        anchor = heading_anchor(heading[3:])
                        self.assertIn(f'id="{anchor}"', overview)
                        self.assertIn(f"({filename}#{anchor})", overview)
            steps = scheduled(plan)
            rows = [line.split("|")[1].strip() for line in activities.splitlines()
                    if line.startswith("| ") and line.split("|")[1].strip().isdigit()]
            self.assertEqual(rows, [str(step["minutes"]) for step in steps])
            for step in steps:
                anchor = heading_anchor(step["id"])
                self.assertIn(f"(evidence.md#op-{anchor})", activities)
                self.assertIn(f'(activities.md#step-{anchor})', evidence)
                self.assertIn(f'id="op-{anchor}"', evidence)
                self.assertIn(f'id="step-{anchor}"', activities)
            for question in plan.get("quiz-questions", []):
                self.assertIn(question["id"], evidence)
                self.assertNotIn(question["id"], activities)
            checks = plan.get("checks", [])
            self.assertEqual(activities.count("#### CHECK@"), len(checks))
            for check in checks:
                ref = check["id"]
                self.assertIn(f"#### {ref}\n", activities)
                self.assertIn(f"(activities.md#{heading_anchor(ref)})", overview)
                self.assertIn(f'(evidence.md#{heading_anchor(ref)})', activities)
                self.assertIn(f'id="{heading_anchor(ref)}"', evidence)
                if check.get("ta-instructions"):
                    self.assertNotIn(check["ta-instructions"], overview + activities + evidence)
            for kind in ("lecture", "lab"):
                if kind in plan:
                    self.assertIn(f"· {plan[kind]['minutes']} minutes", activities)
        defense = pages[self.records / "PLAN-11/activities.md"]
        for part in ("Defense activities · 180 minutes", "150 min", "30 min"):
            self.assertIn(part, defense)

    def test_week_numbers_across_reviews(self):
        plans = self.unchanged_draft()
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
