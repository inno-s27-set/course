"""Exercise the register from editable TOML through the generated reviews."""
import json
from pathlib import Path
from shutil import copytree
from tempfile import TemporaryDirectory
import unittest

from render_competencies import html, load_competencies, model
from render_scope import topic_coverage, topic_memberships, views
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

    def test_problem_links_are_independent_of_prompts_and_plan_keys(self):
        weeks = self.draft()
        plan = weeks["WEEK-99"]
        page = self.root / "WEEK-99/README.md"
        self.assertNotIn("PROB-", views(weeks, self.root)[page])
        plan["problem_id"] = weeks["persistence"]["problem_id"]
        pages = views(weeks, self.root)
        self.assertIn("Which vote counts?", pages[page])
        self.assertIn("(../../problems/prob/PROB-001.md)", pages[page])
        self.assertIn("(../problems/prob/PROB-001.md)", pages[CURRICULUM / "scope.md"])
        for invalid in ("PROB-999", "EX-001", ["PROB-001"]):
            plan["problem_id"] = invalid
            with self.assertRaisesRegex(ValueError, "Invalid PROB reference"):
                views(weeks, self.root)

    def test_optional_exercise_links(self):
        weeks = load_weeks(self.root)
        steps = weeks["persistence"]["activities"]
        page = self.root / "WEEK-03/README.md"
        linked = views(weeks, self.root)
        link = "(../../exercises/ex/EX-001.md)"
        rows = [line for line in linked[page].splitlines() if link in line]
        self.assertEqual(len(rows), 2)
        for row, step in zip(rows, ("compare", "repair")):
            self.assertIn(f"· {step} —", row)
            self.assertIn("W3-02", row)
        for step in steps:
            step.pop("exercise", None)
        standalone = views(weeks, self.root)
        self.assertNotIn(link, standalone[page])
        coverage = CURRICULUM / "topic-coverage.md"
        self.assertEqual(linked[coverage], standalone[coverage])
        for invalid in ("EX-999", "OP-015", ["EX-001"]):
            steps[0]["exercise"] = invalid
            with self.assertRaisesRegex(ValueError, "Invalid EX reference"):
                views(weeks, self.root)

    def test_teaching_links(self):
        weeks = load_weeks(self.root)
        pages = views(weeks, self.root)
        page = pages[self.root / "WEEK-03/README.md"]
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
        self.assertEqual([m for m, _ in weeks["persistence"]["lab"]["tasks"]], [15, 85])
        self.assertEqual(load_competencies()["checks"]["persistence"], {
            "recovery-demo": ["Proposed", "Sample"], "mount-demo": ["Proposed", "Sample"]})

    def test_reading_and_legacy_operations_do_not_imply_roles(self):
        weeks = load_weeks(self.root)
        weeks["setup"]["notes"] = "../topics/containers"
        pages = views(weeks, self.root)
        self.assertIn("| debug | Guided practice |", pages[self.root / "WEEK-07/README.md"])
        # Isolate the legacy format even as the live plan gains explicit roles.
        for step in weeks["count"]["activities"]:
            if "teaching" in step:
                step["operations"] = list(step.pop("teaching"))
        for entry in weeks["count"]["outcomes"] + weeks["count"]["checks"]:
            entry.pop("items", None)
        pages = views(weeks, self.root)
        for ident in ("WEEK-01", "WEEK-07"):
            self.assertNotIn("## Teaching links", pages[self.root / ident / "README.md"])
        self.assertIn("OP-006", pages[self.root / "WEEK-07/README.md"])

    def test_partial_mapping_and_unspecified_help(self):
        weeks = load_weeks(self.root)
        plan = weeks["persistence"]
        del plan["checks"][0]["guidance"]
        del plan["checks"][1]["items"]
        page = views(weeks, self.root)[self.root / "WEEK-03/README.md"]
        self.assertIn("| recovery-demo | Demonstration (unknown) |", page)
        self.assertNotIn("| mount-demo | Demonstration", page)

    def test_topic_evidence_and_gaps(self):
        weeks = load_weeks(self.root)
        weeks["setup"]["notes"] = "../topics/containers"
        plan = weeks["persistence"]
        plan["reviewed_items"] = ["CONCEPT-001"]
        page = views(weeks, self.root)[CURRICULUM / "topic-coverage.md"]
        self.assertNotIn("WEEK-01", page)
        rows = {
            line[3:line.index(" · ")]: line for line in page.splitlines()
            if line.startswith("| [") and "WEEK-03/" in line
        }
        self.assertIn("(guided) | Gap | [W3-02]", rows["CONCEPT-001"])
        self.assertNotIn("mount-demo", rows["PRIN-001"])
        self.assertIn("[mount-demo]", rows["PRIN-002"])
        self.assertIn("Unknown | Unknown | Unknown | Unknown | Unknown", rows["CONCEPT-003"])
        self.assertIn("Unknown | Unknown | Unknown | Unknown | [repair]", rows["OP-010"])
        plan["reviewed_items"] = ["CONCEPT-999"]
        with self.assertRaisesRegex(ValueError, "CONCEPT reference"):
            views(weeks, self.root)

    def test_staging_exercise_and_checks(self):
        weeks = load_weeks(self.root)
        plan = weeks["staging"]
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
        page = views(weeks, self.root)[self.root / "WEEK-04/README.md"]
        self.assertEqual(page.count("(../../exercises/ex/EX-002.md)"), 2)

    def test_networking_across_weeks(self):
        page = views(load_weeks(self.root), self.root)[CURRICULUM / "topic-coverage.md"]
        networking = page.split("## [Networking]", 1)[1].split("\n## ", 1)[0]
        requests = [line for line in networking.splitlines() if line.startswith("| [OP-012")]
        recovery = next(line for line in requests if "WEEK-03/" in line)
        staging = next(line for line in requests if "WEEK-04/" in line)
        self.assertIn("[recovery-demo]", recovery)
        self.assertNotIn("[route-demo]", recovery)
        for label in ("[probe]", "[retest]", "[route-demo]", "[W4-02]"):
            self.assertIn(label, staging)
        containers = page.split("## [Containers]", 1)[1].split("\n## ", 1)[0]
        for section in (containers, networking):
            binding = next(line for line in section.splitlines()
                           if line.startswith("| [CONCEPT-005") and "WEEK-04/" in line)
            self.assertIn("[route-demo]", binding)
        self.assertEqual(page.count("[Week 4](../weeks/WEEK-04/README.md) · 100 min"), 1)

    def test_shared_topics_and_repeated_teaching_after_move(self):
        self.draft()
        folder = self.root / "WEEK-99"
        with (folder / "plan.toml").open("a") as source:
            source.write('\n[lecture]\nintroduce = ["OP-015"]\n')
        members = {"containers": ["OP-015", "CONCEPT-001"], "other": ["OP-015", "OP-012"]}
        for position in (0, 3):
            order = self.order.copy()
            order.insert(position, "WEEK-99")
            weeks = self.schedule(order)
            page = topic_coverage(weeks, members)
            persistence = order.index("WEEK-03") + 1
            self.assertEqual(page.count(f"[Week {persistence}](../weeks/WEEK-03/README.md) · 100 min"), 1)
            self.assertEqual(page.count("[recover]"), 3)
            rows = [
                line for line in page.splitlines() if line.startswith("| [OP-015")
                and ("WEEK-03/" in line or "WEEK-99/" in line)
            ]
            self.assertEqual(len(rows), 4)
            self.assertEqual(rows[:2], rows[2:])
            lecture, lab = rows[:2] if position == 0 else rows[1::-1]
            self.assertIn(f"[Week {position + 1}](../weeks/WEEK-99/README.md) | [Lecture]", lecture)
            self.assertIn(f"[Week {persistence}](../weeks/WEEK-03/README.md)", lab)

    def test_missing_check_classification(self):
        weeks = load_weeks(self.root)
        data = load_competencies()
        del data["checks"]["persistence"]["mount-demo"]
        with self.assertRaisesRegex(ValueError, "Classify every check in persistence"):
            model(weeks, weeks["count"], data)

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
                weeks = load_weeks(self.root)
                records = weeks["persistence"][group]
                record = records if group == "lecture" else records[0]
                record[field] = value
                with self.assertRaisesRegex(ValueError, error):
                    views(weeks, self.root)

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
