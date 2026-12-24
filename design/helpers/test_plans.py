"""Exercise the register from editable Nickel through the generated reviews."""
from pathlib import Path
from shutil import copytree
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import yaml

from render_competencies import html, load_competencies, model
from render_scope import topic_coverage, topic_memberships, views
from render_tools import coverage, inventory, render as render_tools
from simulate_workload import schedule
from plans import CURRICULUM, PLANS, check_sources, export_nickel, load_plans, validate


class PublicSessionTests(unittest.TestCase):
    def test_summary_requires_scope_and_budget_without_private_labs(self):
        with TemporaryDirectory() as directory:
            course = Path(directory)
            source = course / "lectures/lecture-01/session.ncl"
            source.parent.mkdir(parents=True)
            root = course / "design/plans"
            source.write_text('{ minutes = 90, focus = "Predict the result" }')
            self.assertIn("unavailable", check_sources(root))
            for record, error in (('{ minutes = 90 }', "focus"),
                                  ('{ minutes = 0, focus = "Predict" }', "budget"),
                                  ('{ minutes = 90, focus = "Predict", activities = [] }', "activity minutes")):
                source.write_text(record)
                with self.assertRaisesRegex(ValueError, error):
                    check_sources(root)


class PlanTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name) / "design/plans"
        copytree(PLANS, self.root)
        (self.root.parent / "registry.ncl").symlink_to(PLANS.parent / "registry.ncl")
        (self.root.parent / "labs").symlink_to(PLANS.parent / "labs")
        (self.root.parent / "contracts.ncl").symlink_to(PLANS.parent / "contracts.ncl")
        (self.root.parents[1] / "lectures").symlink_to(PLANS.parents[1] / "lectures")
        (self.root.parents[1] / "labs").symlink_to(PLANS.parents[1] / "labs")
        self.records = self.root / "plan"
        self.next_week = len(load_plans(self.root)) + 1
        self.draft_id = f"PLAN-{self.next_week:03}"

    def test_quiz_matches_administration_week(self):
        path = self.records / "PLAN-002/plan.ncl"
        path.write_text(path.read_text().replace("QUIZ-02", "QUIZ-01"))
        with self.assertRaisesRegex(ValueError, "PLAN-002 expects QUIZ-02"):
            load_plans(self.root)

    def draft(self):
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
        for invalid in ("PROB-999", "LAB-03/EX-03", ["PROB-001"]):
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
                **({"quiz": plan["quiz"]} if "quiz" in plan else {}),
                "exercises": list(plan["exercises"]),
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
        self.assertEqual(list(plan["exercises"]), ["LAB-07/EX-01", "LAB-07/EX-02", "LAB-07/EX-03", "LAB-07/EX-04"])
        self.assertEqual([a["id"] for a in plan["activities"] if any("TOOL-024" in op["tools"] for op in a["operations"])],
                         ["LAB-07/EX-03/compare", "LAB-07/EX-04/judge", "LAB-07/EX-04/vary"])
        dependencies = {o["id"]: o["requires"] for o in plan["outcomes"]}
        self.assertEqual(dependencies["OUT-02"], [])
        self.assertEqual(dependencies["OUT-03"], ["OUT-02"])
        for key in ("OUT-04", "OUT-05"):
            self.assertEqual(dependencies[key], [])
        steps = {a["id"]: a for a in plan["activities"]}
        self.assertEqual(steps["LAB-07/EX-04/choose"]["requires"], [])
        self.assertIn("TOOL-023", steps["LAB-07/EX-03/explain"]["operations"][-1]["tools"])
        self.assertEqual(steps["LAB-07/EX-04/choose"]["operations"][0]["role"], "guided")
        self.assertFalse(any(any("TOOL-027" in op["tools"] for op in a["operations"]) for a in plan["activities"]))
        self.assertEqual([c["checkpoint"] for c in plan["checks"] if "checkpoint" in c],
                         ["LAB-07/EX-02/page", "LAB-07/EX-04/judge"])

    def test_lecture_ownership_and_defense(self):
        plans = load_plans(self.root)
        for plan in plans.values():
            week = plan["week"]
            if week == 11:
                self.assertNotIn("lecture", plan)
                self.assertEqual(plan["lab"]["minutes"], 180)
                continue
            path = f"lectures/lecture-{week:02}/session.ncl"
            self.assertIn(path, (self.records / plan["id"] / "plan.ncl").read_text())
            session = export_nickel(self.root.parents[1] / path)
            self.assertEqual("activities" in session, week in (3, 7))
            for step in session.get("activities", []):
                self.assertTrue(step["outcomes"])
        steps = plans["persistence"]["lecture"]["activities"]
        self.assertEqual([step["outcomes"] for step in steps], [["OUT-01"]] + [["OUT-02"]] * 3)

    def test_public_session_and_missing_private_schedule(self):
        labs = self.root.parents[1] / "labs"
        labs.unlink()  # Remove only the temporary symlink.
        self.assertIn("unavailable", check_sources(self.root))
        labs.mkdir()
        (labs / "lab-01").mkdir()
        with self.assertRaisesRegex(ValueError, "lab-01/lab/lab.ncl"):
            check_sources(self.root)

    def test_lecture_tool_summary_excludes_practice_and_allows_unknown_tools(self):
        lecture = self.root.parents[1] / "lectures/lecture-07"
        source = self.root / "session.ncl"
        for name in ("coverage.ncl", "lecture.ncl"):
            (self.root / name).symlink_to(lecture / name)
        # Keep the lecture's relative imports intact when evaluating a modified session.
        text = (lecture / "session.ncl").read_text()
        text = text.replace(" tools = [],", ' tools = ["TOOL-001"],', 1)
        text = text.replace("tools = [r.tools.pgadmin],", "", 1)
        source.write_text(text)
        session = export_nickel(source)
        self.assertNotIn("tools", session["activities"][0]["operations"][0])
        self.assertEqual(session["activities"][1]["operations"][0]["tools"], ["TOOL-001"])
        self.assertEqual(session["demonstrated_tools"], ["TOOL-005"])

    def test_lecture_slide_coverage(self):
        lecture = load_plans(self.root)["count"]["lecture"]
        session = export_nickel(self.root.parents[1] / "lectures/lecture-07/session.ncl")
        steps = lecture["activities"]
        self.assertEqual([step["outcomes"] for step in steps],
                         [["OUT-01"]] * 4 + [["OUT-02"], ["OUT-03"]])
        self.assertEqual(
            [dict(step, outcomes=[f"PLAN-007/{ref}" for ref in step["outcomes"]]) for step in steps],
            session["activities"],
        )
        self.assertEqual(sum(step["minutes"] for step in steps), session["minutes"])
        self.assertEqual([step["stage"] for step in steps], [
            "Motivate", "Explain", "Derive", "Demonstrate", "Compare", "Check understanding"])
        self.assertEqual(lecture["demonstrated_tools"], ["TOOL-005"])
        for step in steps:
            entries = step["coverage"]
            for field in ("teaching",):
                self.assertEqual(step[field], {key: value for entry in entries
                                               for key, value in entry[field].items()})
            for entry in entries:
                self.assertTrue(all(entry[key] for key in ("subject", "method", "level", "slide_id")))
        self.assertEqual([e["slide_id"] for e in steps[3]["coverage"]], ["filter", "join", "refresh"])
        self.assertEqual([op["role"] for op in steps[3]["operations"]], ["introduce"] * 3)
        self.assertIn("tradeoff", steps[4]["coverage"][-1])
        self.assertEqual(steps[-1]["teaching"]["CONCEPT/testing/test_oracle"], "guided")

    def test_direct_software_needs(self):
        plans = load_plans(self.root)
        plan = plans["persistence"]
        for entry in (plan["activities"][0], plan["checks"][0]):
            for field, value in (("software", ["unknown"]), ("software_need", " "), ("no_software", "Paper")):
                with self.subTest(field=field), patch.dict(entry, {field: value}):
                    with self.assertRaisesRegex(ValueError, "Invalid software need"):
                        validate(plans)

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
                "outcomes": ["OUT-01"],
                "teaching": {"CONCEPT/database/composite_key": "introduce"},
                "operations": [dict(action="Query.", result="Rows.", role="introduce", tools=["TOOL-005"])],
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
                "outcomes": ["OUT-01", "OUT-02"],
                "teaching": {"CONCEPT/containers/storage/container_writable_layer": "guided", "PRIN/containers/storage/restart_preserves_writable_layer": "independent"},
                "operations": [dict(action="Predict.", result="One vote per voter.", role="guided", tools=[])],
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
        with patch.dict(plan["activities"][0], {"requires": ["forecast"]}):
            with self.assertRaisesRegex(ValueError, "local prerequisites"):
                validate(plans)
        pages = views(plans, self.root)
        page = pages[self.records / "PLAN-007/README.md"]
        guide = page.split("## Instructor guide")[1]
        self.assertIn("The 180-minute lab includes 100 minutes for the 4 exercises "
                      "and 80 minutes for the shared routine.", guide)
        self.assertLess(guide.index("· model —"), guide.index("· forecast —"))
        self.assertLess(guide.index("· forecast —"), guide.index("· LAB-07/EX-02/inspect —"))
        self.assertIn("**Staff demonstration** · model", guide)
        self.assertIn("**Student practice** · forecast", guide)
        self.assertIn("**Supplied choices** · None", guide)
        self.assertIn("**Supplied choices** · Poll ID", guide)
        self.assertEqual(guide.split("### ", 2)[1].count("**Student decisions**"), 1)
        self.assertIn("Which rows count?", guide)
        self.assertIn("One vote per voter.", guide)
        self.assertIn("1. Predict. One vote per voter.", page)
        self.assertIn("| model | Exposure |", page)
        self.assertIn("TOOL-005", next(r for r in page.splitlines() if r.startswith("| model | 1. ")))
        self.assertIn("TOOL-001", next(r for r in page.splitlines() if r.startswith("| LAB-07/EX-02/inspect | 1. Predict")))
        self.assertIn("PLAN-007/README.md) · 190 min", pages[CURRICULUM / "topic-coverage.md"])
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
            (staff, {"id": "LAB-07/EX-02/inspect"}, "duplicate ID"),
            (staff, {"actor": None}, "actor"),
            (staff, {"support": " "}, "support"),
            (staff, {"teaching": {"CONCEPT/database/composite_key": "guided"}}, "teaching role"),
            (staff, {"decisions": ["Choose"]}, "Student decisions"),
            (staff, {"requires": ["forecast"]}, "earlier activities"),
            (staff, {"outcomes": ["OUT-03"]}, "precedes prerequisite"),
            (student, {"outcomes": ["missing"]}, "outcome references"),
            (student, {"exercise": "LAB-07/EX-99"}, "Unscheduled exercise"),
            (student, {"minutes": 39}, "lecture budget"),
            (student, {"results": [" "]}, "results"),
            (student, {"no_operation": ""}, "operation mapping"),
            (staff, {"no_operation": "Reasoning"}, "operation mapping"),
            (staff, {"operations": [dict(staff["operations"][0], role="guided")]}, "operation role"),
            (staff, {"operations": [dict(staff["operations"][0], result="")]}, "Invalid operation"),
            (staff, {"operations": [dict(staff["operations"][0], requires=["CMP-999"])]}, "CMP reference"),
            (staff, {"operations": [dict(staff["operations"][0], requires=["PRIN/containers/storage/restart_preserves_writable_layer"],
                                         introduces=["PRIN/containers/storage/restart_preserves_writable_layer"])]}, "conflicting"),
        ]:
            with self.subTest(changes=changes), patch.dict(step, changes):
                with self.assertRaisesRegex(ValueError, error):
                    validate(plans)

    def test_required_exercise_links(self):
        plans = load_plans(self.root)
        steps = plans["persistence"]["activities"]
        page = self.records / "PLAN-003/README.md"
        linked = views(plans, self.root)
        for step in steps:
            link = "(brief.md#" + step["exercise"].lower().replace("/", "") + ")"
            rows = [line for line in linked[page].splitlines() if link in line]
            self.assertEqual(len(rows), 2)
            self.assertIn("Lab exercises", rows[0])
            self.assertIn(step["id"], rows[1])
        for invalid in ("LAB-07/EX-99", "CONCEPT/containers/storage/named_volume", ["LAB-03/EX-03"], None):
            steps[0]["exercise"] = invalid
            with self.assertRaisesRegex(ValueError, "exercise order"):
                views(plans, self.root)

    def test_all_weeks_use_local_briefs(self):
        plans = load_plans(self.root)
        pages = views(plans, self.root)
        for plan in plans.values():
            page = pages[self.records / plan["id"] / "README.md"]
            self.assertIn("Implementation — [Instructor brief]", page)
            self.assertNotIn("SV-", page)
            if not plan["exercises"]:
                self.assertTrue(plan["software_requirements"])
        pilot = plans["persistence"]
        for entry in (pilot, pilot["activities"][0], pilot["checks"][0]):
            for field in ("variant", "variants", "software_variant"):
                entry[field] = "SV-004"
                with self.assertRaisesRegex(ValueError, "weekly software variant"):
                    views(plans, self.root)
                del entry[field]

    def test_draft_without_exercises_or_software_requirements(self):
        plans = self.draft()
        self.assertEqual(plans[self.draft_id]["exercises"], {})
        page = views(plans, self.root)[self.records / self.draft_id / "README.md"]
        self.assertIn("[Instructor brief]", page)
        self.assertNotIn("SV-", page)

    def test_container_inspection_precedes_staging(self):
        plans = load_plans(self.root)
        repair = plans["persistence"]["activities"][-1]["operations"]
        self.assertEqual(repair[0]["tools"], ["TOOL-007"])
        self.assertIn("Recreate", repair[1]["action"])
        self.assertEqual(repair[1]["role"], "guided")
        self.assertIn("TOOL-012", repair[1]["tools"])
        probe, retest = plans["staging"]["activities"][1:]
        inspection = next(op for op in probe["operations"] if "TOOL-012" in op["tools"])
        self.assertEqual(inspection["role"], "assume")
        patch, stale, deploy = retest["operations"][:3]
        self.assertIn("TOOL-007", patch["tools"])
        self.assertIn("old build", stale["result"])
        self.assertIn("patched commit", deploy["result"])

    def test_teaching_links(self):
        plans = load_plans(self.root)
        pages = views(plans, self.root)
        page = pages[self.records / "PLAN-003/README.md"]
        self.assertIn("CONCEPT/containers/storage/bind_mount", topic_memberships()["TOPIC/containers/storage"])
        self.assertNotIn("CONCEPT/containers/storage/bind_mount", page)
        for source, role, ref in [
            ("Lecture", "Exposure", "CONCEPT/containers/storage/container_writable_layer"),
            ("LAB-03/EX-03/compare", "3. Guided practice", "CONCEPT/containers/storage/container_writable_layer"),
            ("LAB-03/EX-04/repair", "3. Assumed prerequisite", "CONCEPT/containers/storage/named_volume"),
            ("OUT-02", "Required for outcome", "PRIN/containers/storage/restart_preserves_writable_layer"),
            ("mount-demo", "Demonstration (guided)", "PRIN/containers/storage/replacement_reuses_mounted_data"),
        ]:
            row = next(line for line in page.splitlines() if line.startswith(f"| {source} | {role} |"))
            self.assertIn(ref, row)
            if source == "mount-demo":
                self.assertNotIn("PRIN/containers/storage/restart_preserves_writable_layer", row)
        self.assertIn("Lecture · 90 min", page)
        self.assertIn("Lab · 180 min", page)
        self.assertEqual([m for m, _ in plans["persistence"]["lab"]["tasks"]], [5, 10, 35, 50])
        self.assertEqual(load_competencies()["checks"]["persistence"], {
            "recovery-demo": ["Proposed", "Sample"], "mount-demo": ["Proposed", "Sample"]})

    def test_reading_and_actions_alone_do_not_imply_roles(self):
        plans = load_plans(self.root)
        plans["setup"]["notes"] = "../topics/containers"
        pages = views(plans, self.root)
        self.assertIn("| LAB-07/EX-03/compare | 2. Guided practice |", pages[self.records / "PLAN-007/README.md"])
        plans["count"]["lecture"].pop("activities")
        for step in plans["count"]["activities"]:
            for op in step["operations"]:
                for key in ("requires", "introduces", "practises"):
                    op.pop(key, None)
        for entry in plans["count"]["outcomes"] + plans["count"]["checks"]:
            entry.pop("items", None)
        pages = views(plans, self.root)
        for ident in ("PLAN-001", "PLAN-007"):
            self.assertNotIn("## Teaching links", pages[self.records / ident / "README.md"])
        self.assertIn("capture Ana’s switch to B", pages[self.records / "PLAN-007/README.md"])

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
        plan["reviewed_items"] = ["CONCEPT/containers/storage/container_writable_layer"]
        page = views(plans, self.root)[CURRICULUM / "topic-coverage.md"]
        self.assertNotIn("PLAN-001", page)
        rows = {
            line[3:line.index(" · ")]: line for line in page.splitlines()
            if line.startswith("| [") and "PLAN-003/" in line
        }
        self.assertIn("(guided) | Gap | [PLAN-003/OUT-02]", rows["CONCEPT/containers/storage/container_writable_layer"])
        self.assertNotIn("mount-demo", rows["PRIN/containers/storage/restart_preserves_writable_layer"])
        self.assertIn("[mount-demo]", rows["PRIN/containers/storage/replacement_reuses_mounted_data"])
        self.assertIn("Unknown | Unknown | Unknown | Unknown | Unknown", rows["CONCEPT/containers/storage/bind_mount"])
        self.assertIn("[LAB-03/EX-04/repair]", rows["CONCEPT/containers/storage/named_volume"])
        inspection = next(line for line in page.splitlines() if line.startswith("| [CMP-012") and "PLAN-007/" in line)
        for number in (2, 3, 5):
            self.assertIn(f"[LAB-07/EX-02/inspect](../plans/plan/PLAN-007/README.md#operations-and-tools) · operation {number}", inspection)
        self.assertIn("[lookup]", inspection)
        plan["reviewed_items"] = ["CONCEPT/database/unknown"]
        with self.assertRaisesRegex(ValueError, "CONCEPT reference"):
            views(plans, self.root)

    def test_staging_exercise_and_checks(self):
        plans = load_plans(self.root)
        plan = plans["staging"]
        self.assertEqual([
            (step["id"], step["minutes"], step.get("exercise"), step["outcomes"])
            for step in plan["activities"]
        ], [
            ("LAB-04/EX-01/verify-build", 35, "LAB-04/EX-01", ["OUT-01"]),
            ("LAB-04/EX-02/probe", 35, "LAB-04/EX-02", ["OUT-02"]),
            ("LAB-04/EX-03/retest", 30, "LAB-04/EX-03", ["OUT-03"]),
        ])
        self.assertEqual(load_competencies()["checks"]["staging"], {
            "build-demo": ["Proposed", "Sample"], "route-demo": ["Proposed", "Sample"]})
        self.assertEqual({
            check["id"]: (check["checkpoint"], check["outcomes"], check["guidance"])
            for check in plan["checks"]
        }, {
            "build-demo": ("LAB-04/EX-01/verify-build", ["OUT-01"], "guided"),
            "route-demo": ("LAB-04/EX-03/retest", ["OUT-02", "OUT-03"], "guided"),
        })
        page = views(plans, self.root)[self.records / "PLAN-004/README.md"]
        self.assertEqual(page.count("(brief.md#lab-04ex-02)"), 2)

    def test_networking_across_weeks(self):
        page = views(load_plans(self.root), self.root)[CURRICULUM / "topic-coverage.md"]
        networking = page.split("](../../wiki/networking.md)", 1)[1].split("\n## ", 1)[0]
        requests = [line for line in networking.splitlines() if line.startswith("| [PRIN/networking/loopback_only_publication")]
        recovery = next(line for line in requests if "PLAN-003/" in line)
        staging = next(line for line in requests if "PLAN-004/" in line)
        self.assertNotIn("[recovery-demo]", recovery)
        self.assertNotIn("[route-demo]", recovery)
        for label in ("[LAB-04/EX-02/probe]", "[LAB-04/EX-03/retest]", "[route-demo]", "[PLAN-004/OUT-02]"):
            self.assertIn(label, staging)
        containers = page.split("](../../wiki/containers/storage.md)", 1)[1].split("\n## ", 1)[0]
        for section in (containers, networking):
            binding = next(line for line in section.splitlines()
                           if line.startswith("| [CONCEPT/networking/published_port") and "PLAN-004/" in line)
            self.assertIn("[route-demo]", binding)
        self.assertEqual(page.count("[Week 4](../plans/plan/PLAN-004/README.md) · 100 min"), 1)

    def test_shared_topics_and_repeated_teaching(self):
        self.draft()
        folder = self.records / self.draft_id
        with (folder / "plan.ncl").open("a") as source:
            source.write('& { lecture = { introduce = ["CONCEPT/containers/storage/named_volume"] } }\n')
        members = {"TOPIC/containers/storage": ["CONCEPT/containers/storage/named_volume", "CONCEPT/containers/storage/container_writable_layer"], "TOPIC/networking": ["CONCEPT/containers/storage/named_volume", "CONCEPT/networking/published_port"]}
        page = topic_coverage(load_plans(self.root), members)
        self.assertEqual(page.count("[Week 3](../plans/plan/PLAN-003/README.md) · 170 min"), 1)
        self.assertEqual(page.count("[LAB-03/EX-02/recover]"), 1)
        rows = [
            line for line in page.splitlines() if line.startswith("| [CONCEPT/containers/storage/named_volume")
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

    def test_wiki_membership_and_readings_are_context_only(self):
        members = topic_memberships()
        port = "CONCEPT/networking/published_port"
        for topic in ("TOPIC/networking", "TOPIC/containers/storage"):
            self.assertEqual(members[topic].count(port), 1)
        plans = load_plans(self.root)
        before = topic_coverage(plans, members)
        path = self.records / "PLAN-001/plan.ncl"
        path.write_text('let r = import "../../../registry.ncl" in ' + path.read_text()
                        + '& {readings = [r.topics.containers.storage, r.examples.data_loss_after_redeployment]}')
        pages = views(load_plans(self.root), self.root)
        self.assertEqual(pages[CURRICULUM / "topic-coverage.md"], before)
        for page, prefix in [(pages[CURRICULUM / "scope.md"], "../../"),
                             (pages[path.with_name("README.md")], "../../../../")]:
            self.assertIn(f"({prefix}wiki/containers/storage.md)", page)
            self.assertIn(f"({prefix}wiki/examples/data_loss_after_redeployment.md)", page)
        # Regrouping cannot change minutes or any distinct evidence row.
        ungrouped = topic_coverage(plans, {})
        def evidence(page):
            return {line for line in page.splitlines() if line.startswith(("- [Week", "| ["))
                    and not line.endswith("Unknown | Unknown | Unknown | Unknown | Unknown |")}

        self.assertEqual(evidence(before), evidence(ungrouped))

    def test_invalid_wiki_readings(self):
        plans = load_plans(self.root)
        for ref in ("TOPIC/missing", "EXAMPLE/missing", "CONCEPT/networking/published_port"):
            plans["setup"]["readings"] = [ref]
            with self.subTest(ref=ref), self.assertRaisesRegex(ValueError, "Invalid wiki readings"):
                validate(plans)

    def test_invalid_teaching_links(self):
        for group, field, value, error in [
            ("lecture", "introduce", ["CONCEPT/database/unknown"], "CONCEPT reference"),
            ("activities", "teaching", {"PRIN/database/unknown": "guided"}, "PRIN reference"),
            ("activities", "teaching", {"CONCEPT/containers/storage/named_volume": "graded"}, "teaching role"),
            ("activities", "teaching", {"OP-999": "guided"}, "teaching item"),
            ("outcomes", "items", ["CMP-999"], "CMP reference"),
            ("outcomes", "items", ["CONCEPT/containers/storage/named_volume", "CONCEPT/containers/storage/named_volume"], "distinct"),
            ("checks", "items", ["PRIN/containers/storage/replacement_reuses_mounted_data"], "exceeds linked outcomes"),
            ("checks", "outcomes", ["OUT-06"], "outcome references"),
            ("checks", "outcomes", ["PLAN-007/OUT-01"], "outcome references"),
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
        self.assertIn(f'id="PLAN-007/OUT-03" data-week="{number}"', page)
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
