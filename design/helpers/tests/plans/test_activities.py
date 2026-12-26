"""Check scheduled activities, outcomes and exercise requirements."""
from unittest.mock import patch

from labs import load_lab
from render.render_competencies import load_competencies
from render.render_scope import views
from render.render_lab_readmes import render
from plans import export_nickel, heading_anchor, load_plans, validate

from .support import PlanTestCase


class ActivityTests(PlanTestCase):
    def copy_lab_sources(self, *weeks):
        labs = self.root.parents[1] / "labs"
        original = labs.resolve()
        labs.unlink()  # Edit only temporary copies of the teaching records.
        for week in weeks:
            folder = f"lab-{week}/lab"
            for source in (original / folder).rglob("*.ncl"):
                target = labs / source.relative_to(original)
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(source.read_bytes())
        return labs

    def test_named_steps_match_local_and_scheduled_identities(self):
        probe = self.root / "named.ncl"
        probe.write_text("""
            let session = import "../../lectures/lecture-07/session.ncl" in
            let exercise = import "../../labs/lab-07/lab/exercises/exercise-02/exercise.ncl" in
            let lab = import "../../labs/lab-07/lab/lab.ncl" in
            let ids = fun step => [step.id, step.operation.adapt-lookup.id] in
            {
              local = ids exercise.activity.inspect,
              scheduled = ids lab.exercises.EX-02.activity.inspect,
              lecture = [session.activity.lookup.id, session.activity.lookup.operation.filter-choices.id],
            }
        """)
        self.assertEqual(export_nickel(probe), {
            "local": ["inspect", "adapt-lookup"],
            "scheduled": ["ACT@LAB-07//EX-02//inspect", "OP@LAB-07//EX-02//ACT:inspect//adapt-lookup"],
            "lecture": ["lookup", "OP@PLAN-07//ACT:lookup//filter-choices"],
        })

    def test_orders_are_permutations_of_the_named_fields(self):
        labs = self.copy_lab_sources("07")
        path = labs / "lab-07/lab/exercises/exercise-02/exercise.ncl"
        source = path.read_text()
        for field, key, second in [("activity-order", "inspect", "join"),
                                   ("operation-order", "predict-switch-counts", "adapt-lookup")]:
            start = source.index(field)
            position = source.index(f'"{key}",', start)
            for case, replacement in [("missing", ""), ("duplicate", f'"{second}",'),
                                      ("unknown", '"unknown",')]:
                with self.subTest(field=field, case=case):
                    path.write_text(source[:position] + source[position:].replace(f'"{key}",', replacement, 1))
                    with self.assertRaises(ValueError):
                        export_nickel(path)

    def test_checkpoint_guidance_uses_coverage_categories(self):
        labs = self.copy_lab_sources("07")
        path = labs / "lab-07/lab/exercises/exercise-01/exercise.ncl"
        source = path.read_text()
        for value in ("guided", "independent", "unknown", "unsupported"):
            with self.subTest(value=value):
                path.write_text(source.replace('guidance = "guided"', f'guidance = "{value}"'))
                if value == "unsupported":
                    with self.assertRaises(ValueError):
                        export_nickel(path)
                else:
                    check = export_nickel(path)["checkpoint"]["checks"][0]
                    self.assertEqual(check["guidance"], value)

    def test_plan_uses_current_teaching_records(self):
        labs = self.copy_lab_sources("07")
        setup = labs / "lab-07/lab/exercises/exercise-01/exercise.ncl"
        trace = labs / "lab-07/lab/exercises/exercise-02/exercise.ncl"
        setup.write_text(setup.read_text().replace('baseline = "', 'baseline = "New seed. ', 1)
                         .replace('supplied = ["', 'supplied = ["New materials. ', 1))
        trace.write_text(trace.read_text().replace('support = m%"', 'support = m%"New hint. ', 1))
        plan = export_nickel(self.records / "PLAN-07/plan.ncl")
        self.assertIn("New materials.", plan["materials"])
        self.assertIn("New hint.", plan["instructions"])
        baseline = plan["lab"]["exercises"]["EX-01"]["checkpoint"]["checks"][0]
        self.assertIn("New seed.", baseline["software-need"])
        self.assertNotIn("New seed.", baseline["evidence"])

    def test_checks_are_addressable_by_owner_and_local_id(self):
        probe = self.root / "checks.ncl"
        probe.write_text("""
            let plan = import "plan/PLAN-07/plan.ncl" in
            {
              quiz = plan.check-by-id.quiz.id,
              submission = plan.lab.check-by-id.api-count.id,
              demo = plan.lab.exercises.EX-02.checkpoint.check-by-id.filter-demo.guidance,
            }
        """)
        self.assertEqual(export_nickel(probe), {
            "quiz": "quiz", "submission": "api-count", "demo": "guided",
        })

    def test_check_order_must_list_each_local_id_once(self):
        labs = self.copy_lab_sources("07")
        path = labs / "lab-07/lab/lab.ncl"
        source = path.read_text()
        for case, replacement in [("missing", ""), ("duplicate", '"api-count",'),
                                  ("unknown", '"unknown",')]:
            with self.subTest(case=case):
                path.write_text(source.replace('"api-filter",', replacement, 1))
                with self.assertRaisesRegex(ValueError, "contract"):
                    export_nickel(path)

    def test_check_level_references_in_plan_and_lab(self):
        plan = self.records / "PLAN-07/plan.ncl"
        source = plan.read_text()
        marker = 'kind = "Proposed quiz",'
        for invalid in ('r.competencies.evaluate-check', '"LVL@CMP:evaluate-check//missing/basic"'):
            plan.write_text(source.replace(marker, marker + f" assesses = [{invalid}],"))
            with self.assertRaisesRegex(ValueError, "contract|unknown assessed levels"):
                load_plans(self.root)
        plan.write_text(source)
        labs = self.copy_lab_sources("07")
        exercise = labs / "lab-07/lab/exercises/exercise-02/exercise.ncl"
        exercise.write_text(exercise.read_text().replace(
            'guidance = "guided",', 'guidance = "guided", assesses = ["LVL@CMP:inspect-stored-state//missing/basic"],'))
        with self.assertRaisesRegex(ValueError, "filter-demo: unknown assessed levels"):
            load_lab(labs / "lab-07")

    def test_checks_follow_exercises_then_submission_then_quiz(self):
        source = export_nickel(self.records / "PLAN-07/plan.ncl")
        self.assertEqual([c["id"] for c in source["checks"]], ["quiz"])
        trace = source["lab"]["exercises"]["EX-02"]["checkpoint"]["checks"][0]
        self.assertEqual(trace["id"], "CHECK@LAB-07//EX-02//filter-demo")
        plans = load_plans(self.root)
        checks = plans["count"]["checks"]
        self.assertEqual([c["id"] for c in checks], [
            "CHECK@LAB-07//EX-01//baseline-check", "CHECK@LAB-07//EX-02//filter-demo", "CHECK@LAB-07//EX-03//replay-demo", "CHECK@LAB-07//EX-04//repeat-demo", "CHECK@LAB-07//EX-04//claim",
            "api-filter", "api-count", "report", "quiz"])
        self.assertEqual(checks[1]["checkpoint"], "EX@LAB-07//EX-02")

        self.assertEqual(checks[1]["outcomes"], ["OUT:trace-vote"])
        curriculum = load_competencies()
        self.assertEqual(set(curriculum["pilot"]), {c["id"] for c in checks})
        self.assertEqual(curriculum["pilot"]["CHECK@LAB-07//EX-02//filter-demo"], ["Agreed", "Sample"])
        self.assertEqual(curriculum["check-targets"]["CHECK@LAB-07//EX-02//filter-demo"], [
            "CMP:trace-behavior", "CMP:inspect-stored-state", "CMP:reconcile-metric"])
        page = views(plans, self.root)[self.records / "PLAN-07/README.md"]
        table = page.split("## Assessment coverage", 1)[1]
        rows = [line for line in table.splitlines() if line.startswith("|")][2:]
        self.assertEqual(len(rows), len(checks))
        for row, check in zip(rows, checks):
            self.assertIn(f"{check['kind']} · {check['id']}", row)
            self.assertIn(" ".join(check["evidence"].splitlines()), row)
            self.assertIn(" ".join(check["limit"].splitlines()), row)
            if "assesses" not in check:
                self.assertIn("Indicator levels unresolved", row)

    def test_checkpoint_reordering_preserves_identity_and_prompt_order(self):
        labs = self.copy_lab_sources(*(f"{week:02}" for week in range(1, 11)))
        path = labs / "lab-07/lab/exercises/exercise-04/exercise.ncl"
        source = path.read_text()
        before = load_lab(labs / "lab-07")["EX@LAB-07//EX-04"]["checkpoint"]["checks"]
        path.write_text(source.replace('["repeat-demo", "claim"]', '["claim", "repeat-demo"]'))
        plans = load_plans(self.root)
        questions = plans["count"]["exercises"]["EX@LAB-07//EX-04"]["checkpoint"]["checks"]
        self.assertEqual(questions, before[::-1])
        page = views(plans, self.root)[self.records / "PLAN-07/README.md"]
        student = render(plans["count"]["exercises"]["EX@LAB-07//EX-04"]).decode()
        for output in (page, student):
            first, second = [q["prompt"] for q in questions]
            self.assertEqual((output.count(first), output.count(second)), (1, 1))
            self.assertLess(output.index(first), output.index(second))
        self.assertLess(page.index("ACT@LAB-07//EX-04//vary"), page.index(first))
        for question in questions:
            self.assertIn(question["hint"], page)
            self.assertNotIn(question["hint"], student)
            self.assertNotIn(question["evidence"], student)

    def test_shared_instructor_text_follows_outcome_edits(self):
        labs = self.copy_lab_sources("04", "07")
        for week, matches in {
            "04": {2: ["locate-failed-hop"], 3: ["verify-publication"]},
            "07": {2: ["trace-vote"], 3: ["explain-count", "distinguish-faults"],
                   4: ["evaluate-candidates", "vary-case"]},
        }.items():
            folder = f"lab-{week}/lab"
            plan = self.records / f"PLAN-{week}/plan.ncl"
            definitions = plan.with_name("outcomes.ncl")
            records = {o["key"]: o for o in export_nickel(plan)["outcomes"]}
            for number, keys in matches.items():
                exercise = labs / folder / f"exercises/exercise-{number:02}/exercise.ncl"
                before = export_nickel(exercise)
                for key in keys:
                    outcome = records[key]
                    marker = f"Revised criterion for {key}."
                    definitions.write_text(definitions.read_text().replace(outcome["criterion"], marker))
                    outcome["criterion"] = marker
                    after = export_nickel(exercise)
                    self.assertEqual(after["student"], before["student"])
                    self.assertEqual(after["activities"], before["activities"])
                    ref = f'OUT@PLAN-{week}//{key}'
                    self.assertTrue(any(ref in a["outcomes"] for a in after["activities"]))
                    if week == "04":
                        goal = next(s for s in after["instructor"] if s["heading"] == "Goal")
                        self.assertEqual(goal["text"], outcome["action"] + " " + marker)
                    else:
                        self.assertEqual(after["instructor"]["evidence"],
                                         [records[k]["criterion"] for k in keys])
            self.assertEqual(export_nickel(plan)["outcomes"], list(records.values()))

    def test_missing_outcome_key_fails_in_lecture(self):
        source = self.root.parents[1] / "lectures"
        source.unlink()
        session = source / "lecture-07/session.ncl"
        session.parent.mkdir(parents=True)
        session.write_text(
            'let teaching = import "../../design/plans/teaching.ncl" in '
            'let outcomes = teaching.outcomes (import "../../design/plans/plan/PLAN-07/outcomes.ncl") in '
            'outcomes.trace-vote.criterion')
        self.assertTrue(export_nickel(session))
        session.write_text(session.read_text().replace("trace-vote", "unknown-key"))
        with self.assertRaisesRegex(ValueError, "unknown-key"):
            export_nickel(session)

    def test_outcome_definitions_validate_without_loading_a_plan(self):
        path = self.records / "PLAN-07/outcomes.ncl"
        source = path.read_text()
        self.assertNotIn("id", export_nickel(path)["verify-baseline"])
        for old, new in [
            ("verify-baseline =", "InvalidKey ="),
            ('level = "Apply"', 'level = "Unknown"'),
            ("criterion =", "misspelled ="),
            ("requires = []", 'requires = [], id = "OUT:manual"'),
        ]:
            with self.subTest(new=new):
                path.write_text(source.replace(old, new, 1))
                with self.assertRaises(ValueError):
                    export_nickel(path)

    def test_teaching_order_includes_every_definition(self):
        plan = self.records / "PLAN-07/plan.ncl"
        plan.write_text(plan.read_text().replace("    r.outcomes.plan-07.explain-count,\n", ""))
        with self.assertRaisesRegex(ValueError, "Unscheduled outcomes in PLAN-07.*explain-count"):
            load_plans(self.root)

    def test_changed_vote_scenarios(self):
        plan = load_plans(self.root)["count"]
        self.assertEqual(list(plan["exercises"]), ["EX@LAB-07//EX-01", "EX@LAB-07//EX-02", "EX@LAB-07//EX-03", "EX@LAB-07//EX-04"])
        self.assertEqual([a["id"] for a in plan["activities"] if any("TOOL@TOPIC:python//python-interpreter" in op["tools"] for op in a["operations"])],
                         ["ACT@LAB-07//EX-03//compare", "ACT@LAB-07//EX-04//judge", "ACT@LAB-07//EX-04//vary"])
        dependencies = {o["id"]: o["requires"] for o in plan["outcomes"]}
        self.assertEqual(dependencies["OUT:explain-count"], [])
        self.assertEqual(dependencies["OUT:distinguish-faults"], ["OUT:explain-count"])
        for key in ("OUT:evaluate-candidates", "OUT:vary-case"):
            self.assertEqual(dependencies[key], [])
        steps = {a["id"]: a for a in plan["activities"]}
        self.assertEqual(steps["ACT@LAB-07//EX-04//choose"]["requires"], [])
        self.assertIn("TOOL@TOPIC:browser//browser-devtools", steps["ACT@LAB-07//EX-03//explain"]["operations"][-1]["tools"])
        self.assertEqual(steps["ACT@LAB-07//EX-04//choose"]["operations"][0]["role"], "guided")
        self.assertFalse(any(any("TOOL@TOPIC:integration//lab-script" in op["tools"] for op in a["operations"]) for a in plan["activities"]))
        self.assertEqual([c["checkpoint"] for c in plan["checks"] if "checkpoint" in c],
                         [f"EX@LAB-07//EX-0{i}" for i in (1, 2, 3, 4, 4)])

    def test_direct_software_needs(self):
        plans = load_plans(self.root)
        plan = plans["persistence"]
        for entry in (plan["activities"][0], plan["checks"][0]):
            for field, value in (("software", ["unknown"]), ("software-need", " "), ("no-software", "Paper")):
                with self.subTest(field=field), patch.dict(entry, {field: value}):
                    with self.assertRaisesRegex(ValueError, "Invalid software need"):
                        validate(plans)

    def test_required_exercise_links(self):
        plans = load_plans(self.root)
        steps = plans["persistence"]["activities"]
        page = self.records / "PLAN-03/README.md"
        linked = views(plans, self.root)
        for step in steps:
            link = "(brief.md#" + heading_anchor(step["exercise"]) + ")"
            rows = [line for line in linked[page].splitlines() if link in line]
            self.assertEqual(len(rows), 2)
            self.assertIn("Lab exercises", rows[0])
            self.assertIn(step["id"], rows[1])
        for invalid in ("EX@LAB-07//EX-99", "CONCEPT@TOPIC:containers/storage//named-volume", ["EX@LAB-03//EX-03"], None):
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
                self.assertTrue(plan["software-requirements"])
        pilot = plans["persistence"]
        for entry in (pilot, pilot["activities"][0], pilot["checks"][0]):
            for field in ("variant", "variants", "software-variant", "software_variant"):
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
        self.assertEqual(repair[0]["tools"], ["TOOL@TOPIC:integration//git"])
        self.assertIn("Recreate", repair[1]["action"])
        self.assertEqual(repair[1]["role"], "guided")
        self.assertIn("TOOL@TOPIC:containers/storage//docker-compose", repair[1]["tools"])
        probe, retest = plans["staging"]["activities"][1:]
        inspection = next(op for op in probe["operations"] if "TOOL@TOPIC:containers/storage//docker-compose" in op["tools"])
        self.assertEqual(inspection["role"], "assume")
        patch, stale, deploy = retest["operations"][:3]
        self.assertIn("TOOL@TOPIC:integration//git", patch["tools"])
        self.assertIn("old build", stale["result"])
        self.assertIn("patched commit", deploy["result"])
