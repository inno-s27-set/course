"""Exercise the register from editable Nickel through the generated reviews."""
from pathlib import Path
from shutil import copytree
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import yaml

from render_competencies import html, load_competencies, model
from render_scope import topic_coverage, topic_memberships, variant_assumptions, views
from render_tools import coverage, inventory, render as render_tools
from simulate_workload import schedule
from plans import CURRICULUM, PLANS, load_plans, load_variant, validate, validate_software


class PlanTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name) / "design/plans"
        copytree(PLANS, self.root)
        self.records = self.root / "plan"
        self.next_week = len(load_plans(self.root)) + 1
        self.draft_id = f"PLAN-{self.next_week:03}"

    def draft(self):
        design = self.root.parent
        for path in PLANS.parent.iterdir():
            if path.is_dir() and path.name not in ("plans", "software-variants"):
                (design / path.name).symlink_to(path)
        copytree(PLANS.parent / "software-variants", design / "software-variants")
        ref = f"SV-{self.next_week:03}"
        (design / "software-variants/sv" / f"{ref}.md").write_text(
            "---\nstatus: draft\nassumes: []\nconstraints: []\n"
            f"implementation:\n  status: unverified\n---\n\n# {ref} · Voting\n")
        catalogue = patch("render_scope.HELPERS", design / "helpers")
        catalogue.start()
        self.addCleanup(catalogue.stop)
        folder = self.records / self.draft_id
        folder.mkdir()
        (folder / "plan.ncl").write_text('{ title = "Voting", problem = "Which vote counts?" }\n')
        return load_plans(self.root)

    def test_problem_links_are_independent_of_prompts_and_plan_keys(self):
        plans = self.draft()
        plan = plans[self.draft_id]
        page = self.records / self.draft_id / "README.md"
        self.assertNotIn("PROB-", views(plans, self.root)[page])
        plan["problem_id"] = plans["persistence"]["problem_id"]
        pages = views(plans, self.root)
        self.assertIn("Which vote counts?", pages[page])
        self.assertIn("(../../../problems/prob/PROB-001.md)", pages[page])
        self.assertIn("(../problems/prob/PROB-001.md)", pages[CURRICULUM / "scope.md"])
        for invalid in ("PROB-999", "EX-001", ["PROB-001"]):
            plan["problem_id"] = invalid
            with self.assertRaisesRegex(ValueError, "Invalid PROB reference"):
                views(plans, self.root)

    def test_weekly_sections_and_metadata(self):
        plans = load_plans(self.root)
        pages = views(plans, self.root)
        for plan in plans.values():
            page = pages[self.records / plan["id"] / "README.md"]
            start, metadata, body = page.split("---", 2)
            self.assertEqual(start, "")
            self.assertEqual(yaml.safe_load(metadata), {
                "week": plan["week"], "status": plan["status"],
                "requires": [plans[key]["id"] for key in plan["requires"]],
                **({"exercises": list(plan["exercises"])} if "exercises" in plan else
                   {"software_variant": f"SV-{plan['week']:03}"}),
            })
            self.assertIn("## Overview\n", body)
            for kind in ("lecture", "lab"):
                if kind in plan:
                    label = "Defense" if plan["key"] == "defense" else kind.title()
                    self.assertIn(f"## {label} · {plan[kind]['minutes']} min\n", body)
            if "check" in plan:
                self.assertIn(f"## Check · {plan['level']}\n", body)
            if "limit" in plan:
                self.assertIn("## Depth limit\n", body)

    def test_changed_vote_scenarios(self):
        plan = load_plans(self.root)["count"]
        self.assertEqual(list(plan["exercises"]), ["EX-006", "EX-013", "EX-014"])
        self.assertEqual([a["id"] for a in plan["activities"] if "OP-002" in a.get("teaching", {})],
                         ["EX-013/compare", "EX-013/explain", "EX-014/judge", "EX-014/vary"])
        self.assertFalse(any("OP-009" in a.get("teaching", {}) for a in plan["activities"]))
        self.assertEqual([c["checkpoint"] for c in plan["checks"] if "checkpoint" in c],
                         ["EX-006/page", "EX-014/judge"])

    def test_broken_software_references(self):
        plan = load_plans(self.root)["persistence"]
        variant = load_variant("SV-003")
        change = variant["transitions"]["resume"]
        for entry, field, value in [
            (plan["activities"][0], "software", ["unknown"]),
            (plan["checks"][0], "software", ["unknown"]),
            (change, "from", "missing"),
            (change, "to", "unknown"),
            (change, "fixture", "unknown"),
            (change, "observe", ["unknown"]),
            (variant["states"]["recovered"], "faults", ["unknown"]),
            (variant["capability_observations"], "CAP-001", ["unknown"]),
        ]:
            with self.subTest(field=field, value=value), patch.dict(entry, {field: value}):
                with self.assertRaises(ValueError):
                    validate_software(plan, variant)

    def lecture_plan(self):
        plans = load_plans(self.root)
        plans["count"]["lecture"]["activities"] = [
            {
                "id": "model",
                "software_need": "Project the database.",
                "actor": "staff",
                "minutes": 50,
                "task": "Show the stored choices.",
                "support": "Project the query.",
                "outcomes": ["W7-01"],
                "teaching": {"OP-001": "introduce"},
                "operation_tools": {"OP-001": "TOOL-005"},
                "supplied": ["Poll ID"],
            },
            {
                "id": "forecast",
                "no_software": "Paper prediction.",
                "actor": "student",
                "minutes": 40,
                "task": "Predict the next count.",
                "support": "Leave the rows visible.",
                "requires": ["model"],
                "outcomes": ["W7-01", "W7-02"],
                "teaching": {"CONCEPT-001": "guided", "PRIN-001": "independent"},
                "no_operation": "Reason from the projected rows.",
                "decisions": ["Which rows count?"],
                "supplied": [],
                "results": ["One vote per voter."],
            },
        ]
        validate(plans)
        return plans

    def test_lecture_guide_and_lab_clock(self):
        plans = self.lecture_plan()
        plan = plans["count"]
        plan["activities"][0]["requires"] = ["forecast"]
        pages = views(plans, self.root)
        page = pages[self.records / "PLAN-007/README.md"]
        guide = page.split("## Instructor guide")[1].split("## Software variant")[0]
        self.assertIn("The 180-minute lab includes 100 minutes for the 2 investigations "
                      "and 80 minutes for the shared routine.", guide)
        self.assertLess(guide.index("· model —"), guide.index("· forecast —"))
        self.assertLess(guide.index("· forecast —"), guide.index("· EX-006/inspect —"))
        self.assertIn("**Staff demonstration** · model", guide)
        self.assertIn("**Student practice** · forecast", guide)
        self.assertIn("**Supplied choices** · None", guide)
        self.assertIn("**Supplied choices** · Poll ID", guide)
        self.assertEqual(guide.split("### ", 2)[1].count("**Student decisions**"), 1)
        self.assertIn("Which rows count?", guide)
        self.assertIn("One vote per voter.", guide)
        self.assertIn("No separate operation. Reason from the projected rows.", page)
        self.assertIn("| model | Exposure |", page)
        self.assertIn("TOOL-005", next(r for r in page.splitlines() if r.startswith("| model | [OP")))
        self.assertIn("TOOL-001", next(r for r in page.splitlines() if r.startswith("| EX-006/inspect | [OP")))
        self.assertIn("PLAN-007/README.md) · 175 min", pages[CURRICULUM / "topic-coverage.md"])
        self.assertEqual(schedule(plan, 5, 10), schedule(load_plans()["count"], 5, 10))
        db = model(plans, plan, load_competencies())
        self.addCleanup(db.close)
        self.assertEqual(db.execute("SELECT sum(minutes) FROM item WHERE week=7").fetchone()[0], 100)
        uses, _ = coverage(plan, load_competencies()["pilot"], inventory())
        self.assertEqual([(u.category, u.source) for u in uses if u.tool == "TOOL-005"],
                         [("Demonstrated", "lecture"), ("Demonstrated", "model")])

    def test_empty_and_omitted_lecture(self):
        plans = load_plans(self.root)
        page = self.records / "PLAN-003/README.md"
        plans["persistence"]["lecture"].pop("activities", None)
        plans["persistence"]["activities"][0].pop("requires", None)
        self.assertNotIn("No individual lecture activities", views(plans, self.root)[page])
        plans["persistence"]["lecture"]["activities"] = []
        self.assertIn("No individual lecture activities", views(plans, self.root)[page])

    def test_invalid_lecture(self):
        plans = self.lecture_plan()
        staff, student = plans["count"]["lecture"]["activities"]
        for step, changes, error in [
            (staff, {"id": "EX-006/inspect"}, "duplicate ID"),
            (staff, {"actor": None}, "actor"),
            (staff, {"support": " "}, "support"),
            (staff, {"teaching": {"OP-001": "guided"}}, "teaching role"),
            (staff, {"decisions": ["Choose"]}, "Student decisions"),
            (staff, {"requires": ["forecast"]}, "earlier activities"),
            (staff, {"outcomes": ["W7-02"]}, "precedes prerequisite"),
            (student, {"outcomes": ["missing"]}, "outcome references"),
            (student, {"exercise": "EX-999"}, "Unscheduled exercise"),
            (student, {"minutes": 39}, "lecture budget"),
            (student, {"investigation": 1}, "Lecture activity"),
            (student, {"results": [" "]}, "results"),
            (student, {"no_operation": ""}, "operation mapping"),
            (staff, {"no_operation": "Reasoning"}, "operation mapping"),
            (staff, {"operation_tools": {"OP-001": "TOOL-006"}}, "Invalid tool"),
            (staff, {"operation_tools": {"OP-003": "TOOL-003"}}, "Unused"),
        ]:
            with self.subTest(changes=changes), patch.dict(step, changes):
                with self.assertRaisesRegex(ValueError, error):
                    validate(plans)

    def test_optional_exercise_links(self):
        plans = load_plans(self.root)
        steps = plans["persistence"]["activities"]
        page = self.records / "PLAN-003/README.md"
        linked = views(plans, self.root)
        link = "(../../../exercises/ex/EX-001.md)"
        rows = [line for line in linked[page].splitlines() if link in line]
        self.assertEqual(len(rows), 3)
        self.assertIn("Lab exercises", rows.pop(0))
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

    def test_all_variant_records_link_to_known_items(self):
        for path in (PLANS.parent / "software-variants/sv").glob("*.md"):
            with self.subTest(record=path.name):
                variant_assumptions(path.stem)

    def test_variant_frontmatter(self):
        self.draft()
        ref = f"SV-{self.next_week:03}"
        path = self.root.parent / "software-variants/sv" / f"{ref}.md"
        source = path.read_text()
        for old, new in (("---", "~~~"), ("assumes: []", "assumes: ["),
                         ("assumes: []", "assumes: OP-015"), ("draft", "unknown"),
                         ("unverified", "unknown"), ("constraints: []", "constraints: [CON-999]")):
            with self.subTest(new=new), self.assertRaises(ValueError):
                path.write_text(source.replace(old, new))
                variant_assumptions(ref)

    def test_one_variant_per_week(self):
        plans = load_plans(self.root)
        pages = views(plans, self.root)
        expected = {f"SV-{plan['week']:03}" for plan in plans.values()}
        self.assertEqual(expected, {p.stem for p in (PLANS.parent / "software-variants/sv").glob("*.md")})
        for plan in plans.values():
            page = pages[self.records / plan["id"] / "README.md"]
            if "exercises" in plan:
                self.assertIn("Implementation — [Instructor brief]", page)
                self.assertNotIn("SV-", page)
                continue
            self.assertIn(f"### Teaching materials\n\n- Software variant — [SV-{plan['week']:03} ·", page)
        pilot = plans["persistence"]
        for entry in (pilot, pilot["activities"][0]):
            for field in ("variant", "variants"):
                entry[field] = "SV-004"
                with self.assertRaisesRegex(ValueError, "week number"):
                    views(plans, self.root)
                del entry[field]

    def test_missing_weekly_variant(self):
        plans = self.draft()
        (self.root.parent / f"software-variants/sv/SV-{self.next_week:03}.md").unlink()
        with self.assertRaisesRegex(ValueError, "Invalid SV reference"):
            views(plans, self.root)

    def test_variant_preparation_precedes_use(self):
        plans = load_plans(self.root)
        staging = self.records / "PLAN-004/README.md"
        self.assertIn("Guided practice in PLAN-003 repair", views(plans, self.root)[staging])
        pilot = plans["persistence"]
        pilot["lecture"]["introduce"].append("OP-015")
        with patch("render_scope.variant_assumptions", return_value=["OP-015", "OP-007"]):
            page = views(plans, self.root)[self.records / "PLAN-003/README.md"]
        self.assertIn("No earlier teaching mapped", page)
        self.assertIn("Exposure only in PLAN-003 lecture", page)
        self.assertIn("Guided practice in PLAN-003 recover", page)
        self.assertIn("Guided practice in PLAN-003 compare", page)

    def test_teaching_links(self):
        plans = load_plans(self.root)
        pages = views(plans, self.root)
        page = pages[self.records / "PLAN-003/README.md"]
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
        self.assertIn("| EX-013/compare | Guided practice |", pages[self.records / "PLAN-007/README.md"])
        # Isolate the legacy format even as the live plan gains explicit roles.
        plans["count"]["lecture"].pop("activities")
        for step in plans["count"]["activities"]:
            if "teaching" in step:
                step["operations"] = list(step.pop("teaching"))
        for entry in plans["count"]["outcomes"] + plans["count"]["checks"]:
            entry.pop("items", None)
        pages = views(plans, self.root)
        for ident in ("PLAN-001", "PLAN-007"):
            self.assertNotIn("## Teaching links", pages[self.records / ident / "README.md"])
        self.assertIn("OP-006", pages[self.records / "PLAN-007/README.md"])

    def test_partial_mapping_and_unspecified_help(self):
        plans = load_plans(self.root)
        plan = plans["persistence"]
        del plan["checks"][0]["guidance"]
        del plan["checks"][1]["items"]
        page = views(plans, self.root)[self.records / "PLAN-003/README.md"]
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
        page = views(plans, self.root)[self.records / "PLAN-004/README.md"]
        self.assertEqual(page.count("(../../../exercises/ex/EX-002.md)"), 3)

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
        self.assertEqual(page.count("[Week 4](../plans/plan/PLAN-004/README.md) · 100 min"), 1)

    def test_shared_topics_and_repeated_teaching(self):
        self.draft()
        folder = self.records / self.draft_id
        with (folder / "plan.ncl").open("a") as source:
            source.write('& { lecture = { introduce = ["OP-015"] } }\n')
        members = {"containers": ["OP-015", "CONCEPT-001"], "other": ["OP-015", "OP-012"]}
        page = topic_coverage(load_plans(self.root), members)
        self.assertEqual(page.count("[Week 3](../plans/plan/PLAN-003/README.md) · 100 min"), 1)
        self.assertEqual(page.count("[recover]"), 3)
        rows = [
            line for line in page.splitlines() if line.startswith("| [OP-015")
            and ("PLAN-003/" in line or f"{self.draft_id}/" in line)
        ]
        self.assertEqual(len(rows), 4)
        self.assertEqual(rows[:2], rows[2:])
        lab, lecture = rows[:2]
        self.assertIn(f"[Week {self.next_week}](../plans/plan/{self.draft_id}/README.md) | [Lecture]", lecture)
        self.assertIn("[Week 3](../plans/plan/PLAN-003/README.md)", lab)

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
        self.assertIn("Which vote counts?", pages[self.records / self.draft_id / "README.md"])
        self.assertIn("Voting | draft | — | —", pages[self.root / "README.md"])
        self.assertIn("Which vote counts?", pages[CURRICULUM / "scope.md"])
        db = model(plans, plans["count"], load_competencies())
        self.addCleanup(db.close)
        self.assertIn("Which vote counts?", html(db, plans["count"]))

    def test_week_numbers_across_reviews(self):
        plans = self.draft()
        number = 7
        pages = views(plans, self.root)
        self.assertIn(f"| {number} | [PLAN-007](plan/PLAN-007/README.md)", pages[self.root / "README.md"])
        self.assertIn(f"[Week {number}](../../README.md)", pages[self.records / "PLAN-007/README.md"])
        self.assertIn("[PLAN-007](../PLAN-007/README.md)", pages[self.records / "PLAN-008/README.md"])
        self.assertIn(f"## Week {number} — " + plans["count"]["title"], pages[CURRICULUM / "scope.md"])
        data = load_competencies()
        db = model(plans, plans["count"], data)
        self.addCleanup(db.close)
        page = html(db, plans["count"])
        self.assertIn(f"field('pilot').onclick=()=>select('{number}')", page)
        self.assertIn(f'id="W7-03" data-week="{number}"', page)
        tools = render_tools(plans, data)
        self.assertIn(f"[W{number}](#tool-005)", tools)

    def test_invalid_week_directories(self):
        folder = self.records / "PLAN-003"
        for name, reason in [("PLAN-03", "Invalid plan ID"), ("PLAN-099", "Expected PLAN-003")]:
            with self.subTest(name=name):
                folder.rename(self.records / name)
                with self.assertRaisesRegex(ValueError, reason):
                    load_plans(self.root)
                (self.records / name).rename(folder)
        (folder / "plan.ncl").unlink()
        with self.assertRaisesRegex(ValueError, "Missing PLAN-003/plan.ncl"):
            load_plans(self.root)

    def test_plan_contract_reports_source_for_invalid_session(self):
        path = self.records / "PLAN-001/plan.ncl"
        path.write_text('{ title = "Draft", problem = "Which vote counts?", lecture = 90 }')
        with self.assertRaisesRegex(ValueError, r"PLAN-001/plan\.ncl:"):
            load_plans(self.root)

    def test_forward_prerequisite(self):
        path = self.records / "PLAN-001/plan.ncl"
        path.write_text(path.read_text().replace("requires = []", 'requires = ["count"]'))
        with self.assertRaisesRegex(ValueError, "earlier plans"):
            load_plans(self.root)

    def test_session_budgets(self):
        self.draft()
        for kind in ("lecture", "lab"):
            plans = load_plans(self.root)
            session = plans[self.draft_id][kind] = {"minutes": 20, "tasks": [[20, "Predict"]]}
            page = views(plans, self.root)[self.records / self.draft_id / "README.md"]
            self.assertIn("20 min — Predict", page)
            session["minutes"] = 15
            with self.assertRaisesRegex(ValueError, kind + " minutes"):
                views(plans, self.root)


if __name__ == "__main__":
    unittest.main()
