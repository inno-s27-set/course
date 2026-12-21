"""Exercise the register from editable TOML through the generated reviews."""
import json
from pathlib import Path
from shutil import copytree
from tempfile import TemporaryDirectory
import unittest

from render_competencies import html, load_competencies, model
from render_scope import topic_coverage, topic_memberships, views
from render_tools import render as render_tools
from plans import CURRICULUM, PLANS, load_plans


class PlanTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name) / "plans"
        copytree(PLANS, self.root)
        self.order = [plan["id"] for plan in load_plans(self.root).values()]

    def schedule(self, order):
        (self.root / "schedule.toml").write_text("order = " + json.dumps(order))
        return load_plans(self.root)

    def draft(self):
        folder = self.root / "PLAN-099"
        folder.mkdir()
        (folder / "plan.toml").write_text('title = "Voting"\nproblem = "Which vote counts?"\n')
        return self.schedule([*self.order, folder.name])

    def test_problem_links_are_independent_of_prompts_and_plan_keys(self):
        plans = self.draft()
        plan = plans["PLAN-099"]
        page = self.root / "PLAN-099/README.md"
        self.assertNotIn("PROB-", views(plans, self.root)[page])
        plan["problem_id"] = plans["persistence"]["problem_id"]
        pages = views(plans, self.root)
        self.assertIn("Which vote counts?", pages[page])
        self.assertIn("(../../problems/prob/PROB-001.md)", pages[page])
        self.assertIn("(../problems/prob/PROB-001.md)", pages[CURRICULUM / "scope.md"])
        for invalid in ("PROB-999", "EX-001", ["PROB-001"]):
            plan["problem_id"] = invalid
            with self.assertRaisesRegex(ValueError, "Invalid PROB reference"):
                views(plans, self.root)

    def test_optional_exercise_links(self):
        plans = load_plans(self.root)
        steps = plans["persistence"]["activities"]
        page = self.root / "PLAN-003/README.md"
        linked = views(plans, self.root)
        link = "(../../exercises/ex/EX-001.md)"
        rows = [line for line in linked[page].splitlines() if link in line]
        self.assertEqual(len(rows), 2)
        for row, step in zip(rows, ("compare", "repair")):
            self.assertIn(f"· {step} —", row)
            self.assertIn("W3-02", row)
        for step in steps:
            step.pop("exercise", None)
        standalone = views(plans, self.root)
        self.assertNotIn(link, standalone[page])
        coverage = CURRICULUM / "topic-coverage.md"
        self.assertEqual(linked[coverage], standalone[coverage])
        for invalid in ("EX-999", "OP-015", ["EX-001"]):
            steps[0]["exercise"] = invalid
            with self.assertRaisesRegex(ValueError, "Invalid EX reference"):
                views(plans, self.root)

    def test_teaching_links(self):
        plans = load_plans(self.root)
        pages = views(plans, self.root)
        page = pages[self.root / "PLAN-003/README.md"]
        self.assertIn("CONCEPT-003", topic_memberships()["containers"])
        self.assertNotIn("CONCEPT-003", page)
        for source, role, ref in [
            ("Lecture", "Exposure", "CONCEPT-001"),
            ("compare", "Guided practice", "OP-015"),
            ("repair", "Assumed prerequisite", "OP-010"),
            ("W3-02", "Required for outcome", "PRIN-001"),
            ("mount-demo", "Demonstration (guided)", "PRIN-002"),
        ]:
            row = next(line for line in page.splitlines() if line.startswith(f"| {source} | {role} |"))
            self.assertIn(ref, row)
            if source == "mount-demo":
                self.assertNotIn("PRIN-001", row)
        self.assertIn("Lecture · 90 min", page)
        self.assertIn("Lab · 180 min", page)
        self.assertEqual([m for m, _ in plans["persistence"]["lab"]["tasks"]], [15, 85])
        self.assertEqual(load_competencies()["checks"]["persistence"], {
            "recovery-demo": ["Proposed", "Sample"], "mount-demo": ["Proposed", "Sample"]})

    def test_reading_and_legacy_operations_do_not_imply_roles(self):
        plans = load_plans(self.root)
        plans["setup"]["notes"] = "../topics/containers"
        pages = views(plans, self.root)
        self.assertIn("| debug | Guided practice |", pages[self.root / "PLAN-007/README.md"])
        # Isolate the legacy format even as the live plan gains explicit roles.
        for step in plans["count"]["activities"]:
            if "teaching" in step:
                step["operations"] = list(step.pop("teaching"))
        for entry in plans["count"]["outcomes"] + plans["count"]["checks"]:
            entry.pop("items", None)
        pages = views(plans, self.root)
        for ident in ("PLAN-001", "PLAN-007"):
            self.assertNotIn("## Teaching links", pages[self.root / ident / "README.md"])
        self.assertIn("OP-006", pages[self.root / "PLAN-007/README.md"])

    def test_partial_mapping_and_unspecified_help(self):
        plans = load_plans(self.root)
        plan = plans["persistence"]
        del plan["checks"][0]["guidance"]
        del plan["checks"][1]["items"]
        page = views(plans, self.root)[self.root / "PLAN-003/README.md"]
        self.assertIn("| recovery-demo | Demonstration (unknown) |", page)
        self.assertNotIn("| mount-demo | Demonstration", page)

    def test_topic_evidence_and_gaps(self):
        plans = load_plans(self.root)
        plans["setup"]["notes"] = "../topics/containers"
        plan = plans["persistence"]
        plan["reviewed_items"] = ["CONCEPT-001"]
        page = views(plans, self.root)[CURRICULUM / "topic-coverage.md"]
        self.assertNotIn("PLAN-001", page)
        rows = {
            line[3:line.index(" · ")]: line for line in page.splitlines()
            if line.startswith("| [") and "PLAN-003/" in line
        }
        self.assertIn("(guided) | Gap | [W3-02]", rows["CONCEPT-001"])
        self.assertNotIn("mount-demo", rows["PRIN-001"])
        self.assertIn("[mount-demo]", rows["PRIN-002"])
        self.assertIn("Unknown | Unknown | Unknown | Unknown | Unknown", rows["CONCEPT-003"])
        self.assertIn("Unknown | Unknown | Unknown | Unknown | [repair]", rows["OP-010"])
        plan["reviewed_items"] = ["CONCEPT-999"]
        with self.assertRaisesRegex(ValueError, "CONCEPT reference"):
            views(plans, self.root)

    def test_staging_exercise_and_checks(self):
        plans = load_plans(self.root)
        plan = plans["staging"]
        self.assertEqual([
            (step["id"], step["minutes"], step.get("exercise"), step["outcomes"])
            for step in plan["activities"]
        ], [
            ("verify-build", 35, None, ["W4-01"]),
            ("probe", 35, "EX-002", ["W4-02"]),
            ("retest", 30, "EX-002", ["W4-02"]),
        ])
        self.assertEqual(load_competencies()["checks"]["staging"], {
            "build-demo": ["Proposed", "Sample"], "route-demo": ["Proposed", "Sample"]})
        self.assertEqual({
            check["id"]: (check["checkpoint"], check["outcomes"], check["guidance"])
            for check in plan["checks"]
        }, {
            "build-demo": ("verify-build", ["W4-01"], "guided"),
            "route-demo": ("retest", ["W4-02"], "guided"),
        })
        page = views(plans, self.root)[self.root / "PLAN-004/README.md"]
        self.assertEqual(page.count("(../../exercises/ex/EX-002.md)"), 2)

    def test_networking_across_weeks(self):
        page = views(load_plans(self.root), self.root)[CURRICULUM / "topic-coverage.md"]
        networking = page.split("## [Networking]", 1)[1].split("\n## ", 1)[0]
        requests = [line for line in networking.splitlines() if line.startswith("| [OP-012")]
        recovery = next(line for line in requests if "PLAN-003/" in line)
        staging = next(line for line in requests if "PLAN-004/" in line)
        self.assertIn("[recovery-demo]", recovery)
        self.assertNotIn("[route-demo]", recovery)
        for label in ("[probe]", "[retest]", "[route-demo]", "[W4-02]"):
            self.assertIn(label, staging)
        containers = page.split("## [Containers]", 1)[1].split("\n## ", 1)[0]
        for section in (containers, networking):
            binding = next(line for line in section.splitlines()
                           if line.startswith("| [CONCEPT-005") and "PLAN-004/" in line)
            self.assertIn("[route-demo]", binding)
        self.assertEqual(page.count("[Week 4](../plans/PLAN-004/README.md) · 100 min"), 1)

    def test_shared_topics_and_repeated_teaching_after_move(self):
        self.draft()
        folder = self.root / "PLAN-099"
        with (folder / "plan.toml").open("a") as source:
            source.write('\n[lecture]\nintroduce = ["OP-015"]\n')
        members = {"containers": ["OP-015", "CONCEPT-001"], "other": ["OP-015", "OP-012"]}
        for position in (0, 3):
            order = self.order.copy()
            order.insert(position, "PLAN-099")
            plans = self.schedule(order)
            page = topic_coverage(plans, members)
            persistence = order.index("PLAN-003") + 1
            self.assertEqual(page.count(f"[Week {persistence}](../plans/PLAN-003/README.md) · 100 min"), 1)
            self.assertEqual(page.count("[recover]"), 3)
            rows = [
                line for line in page.splitlines() if line.startswith("| [OP-015")
                and ("PLAN-003/" in line or "PLAN-099/" in line)
            ]
            self.assertEqual(len(rows), 4)
            self.assertEqual(rows[:2], rows[2:])
            lecture, lab = rows[:2] if position == 0 else rows[1::-1]
            self.assertIn(f"[Week {position + 1}](../plans/PLAN-099/README.md) | [Lecture]", lecture)
            self.assertIn(f"[Week {persistence}](../plans/PLAN-003/README.md)", lab)

    def test_missing_check_classification(self):
        plans = load_plans(self.root)
        data = load_competencies()
        del data["checks"]["persistence"]["mount-demo"]
        with self.assertRaisesRegex(ValueError, "Classify every check in persistence"):
            model(plans, plans["count"], data)

    def test_invalid_members(self):
        valid = "[OP-015 · Inspect a running container](../operations/op/OP-015.md)"
        guide = self.root / "guide.md"
        guide.write_text(f"## Members\n\n- {valid}\n")
        self.assertEqual(topic_memberships(self.root), {"guide": ["OP-015"]})
        for member in (valid, "OP-015", valid.replace("OP-015", "OP-999"),
                       valid.replace("OP-015.md", "OP-012.md"),
                       "[TOOL-011 · Docker](../tools/tool/TOOL-011.md)"):
            with self.subTest(member=member), self.assertRaises(ValueError):
                guide.write_text(f"## Members\n\n- {valid}\n- {member}\n")
                topic_memberships(self.root)

    def test_invalid_teaching_links(self):
        for group, field, value, error in [
            ("lecture", "introduce", ["CONCEPT-999"], "CONCEPT reference"),
            ("activities", "teaching", {"PRIN-999": "guided"}, "PRIN reference"),
            ("activities", "teaching", {"OP-015": "graded"}, "teaching role"),
            ("activities", "teaching", {"OP-999": "guided"}, "OP reference"),
            ("outcomes", "items", ["CMP-001"], "teaching item"),
            ("outcomes", "items", ["OP-015", "OP-015"], "distinct"),
            ("checks", "items", ["PRIN-002"], "exceeds linked outcomes"),
            ("checks", "outcomes", ["W7-01"], "outcome references"),
            ("checks", "guidance", "graded", "guidance"),
            ("activities", "minutes", 16, "activity minutes"),
        ]:
            with self.subTest(group=group, value=value):
                plans = load_plans(self.root)
                records = plans["persistence"][group]
                record = records if group == "lecture" else records[0]
                record[field] = value
                with self.assertRaisesRegex(ValueError, error):
                    views(plans, self.root)

    def test_partial_draft(self):
        plans = self.draft()
        pages = views(plans, self.root)
        self.assertIn("Which vote counts?", pages[self.root / "PLAN-099/README.md"])
        self.assertIn("Voting | draft | — | —", pages[self.root / "README.md"])
        self.assertIn("Which vote counts?", pages[CURRICULUM / "scope.md"])
        db = model(plans, plans["count"], load_competencies())
        self.addCleanup(db.close)
        self.assertIn("Which vote counts?", html(db, plans["count"]))

    def test_reorder(self):
        self.draft()
        order = self.order.copy()
        order.insert(order.index("PLAN-007"), "PLAN-099")
        plans = self.schedule(order)
        number = order.index("PLAN-007") + 1
        pages = views(plans, self.root)
        self.assertIn(f"| {number} | [PLAN-007](PLAN-007/README.md)", pages[self.root / "README.md"])
        self.assertIn(f"[Week {number}](../README.md)", pages[self.root / "PLAN-007/README.md"])
        self.assertIn("[PLAN-007](../PLAN-007/README.md)", pages[self.root / "PLAN-008/README.md"])
        self.assertIn(f"## Week {number} — " + plans["count"]["title"], pages[CURRICULUM / "scope.md"])
        data = load_competencies()
        db = model(plans, plans["count"], data)
        self.addCleanup(db.close)
        page = html(db, plans["count"])
        self.assertIn(f"field('pilot').onclick=()=>select('{number}')", page)
        self.assertIn(f'id="W7-03" data-week="{number}"', page)
        tools = render_tools(plans, plans["count"], data["pilot"])
        self.assertIn(f"[W{number}](#tool-005)", tools)

    def test_invalid_schedule(self):
        for order, reason in [([*self.order, self.order[0]], "Duplicate"),
                              ([*self.order, "PLAN-98"], "Invalid plan ID"),
                              ([*self.order, "PLAN-098"], "Unknown"),
                              (self.order[::-1], "earlier plans")]:
            with self.subTest(reason=reason), self.assertRaisesRegex(ValueError, reason):
                self.schedule(order)

    def test_session_budgets(self):
        self.draft()
        for kind in ("lecture", "lab"):
            plans = load_plans(self.root)
            session = plans["PLAN-099"][kind] = {"minutes": 20, "tasks": [[20, "Predict"]]}
            page = views(plans, self.root)[self.root / "PLAN-099/README.md"]
            self.assertIn("20 min — Predict", page)
            session["minutes"] = 15
            with self.assertRaisesRegex(ValueError, kind + " minutes"):
                views(plans, self.root)


if __name__ == "__main__":
    unittest.main()
