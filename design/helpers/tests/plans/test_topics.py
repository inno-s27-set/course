"""Check teaching links and topic evidence across weeks."""
from copy import deepcopy

from competency_model import load_competencies, model
from course_evidence import CourseEvidence, topic_memberships
from render.render_scope import views
from plans import check_targets, export_nickel, load_plans, validate

from .support import PlanTestCase, unchanged_plans, write_draft


class TopicTests(PlanTestCase):
    share_draft_path = True

    def test_teaching_links(self):
        plans = unchanged_plans()
        pages = views(plans, self.root)
        page = pages[self.records / "PLAN-03/evidence.md"]
        self.assertIn("CONCEPT@TOPIC:containers/storage//bind-mount", topic_memberships()["TOPIC:containers/storage"])
        self.assertNotIn("CONCEPT@TOPIC:containers/storage//bind-mount", page)
        for source, role, ref in [
            ("Lecture", "Exposure", "CONCEPT@TOPIC:containers/storage//container-writable-layer"),
            ("ACT@LAB-03//EX-03//compare", "3. Guided practice", "CONCEPT@TOPIC:containers/storage//container-writable-layer"),
            ("ACT@LAB-03//EX-04//repair", "3. Assumed prerequisite", "CONCEPT@TOPIC:containers/storage//named-volume"),
            ("ACT@LAB-03//EX-03//compare", "2. Guided practice", "PRIN@TOPIC:containers/storage//restart-preserves-writable-layer"),
            ("CHECK@LAB-03//EX-04//mount-demo", "Demonstration (guided)", "PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data"),
        ]:
            row = next(line for line in page.splitlines() if line.startswith(f"| {source} | {role} |"))
            self.assertIn(ref, row)
            if source == "CHECK@LAB-03//EX-04//mount-demo":
                self.assertNotIn("PRIN@TOPIC:containers/storage//restart-preserves-writable-layer", row)
        self.assertNotIn("Software Project —", page)
        page = pages[self.records / "PLAN-03/README.md"]
        self.assertIn("Lecture · 90 min", page)
        self.assertIn("Lab · 180 min", page)
        self.assertEqual([m for m, _ in plans["persistence"]["lab"]["tasks"]], [5, 10, 35, 50])
        self.assertEqual(load_competencies()["checks"]["persistence"], {
            "CHECK@LAB-03//EX-01//baseline": ["Proposed", "Practice"],
            "CHECK@LAB-03//EX-02//recovery-demo": ["Proposed", "Sample"],
            "CHECK@LAB-03//EX-03//storage": ["Proposed", "Practice"],
            "CHECK@LAB-03//EX-04//mount-demo": ["Proposed", "Sample"]})

    def test_reading_and_actions_alone_do_not_imply_roles(self):
        plans = unchanged_plans()
        pages = views(plans, self.root)
        self.assertIn("| ACT@LAB-07//EX-03//compare | 2. Guided practice |", pages[self.records / "PLAN-07/evidence.md"])
        plans["count"]["lecture"].pop("activities")
        for step in plans["count"]["activities"]:
            for op in step["operations"]:
                op.update(requires={}, practises={})
                op.pop("introduces", None)
        pages = views(plans, self.root)
        self.assertIn("## Teaching links", pages[self.records / "PLAN-01/evidence.md"])
        self.assertIn("## Teaching links", pages[self.records / "PLAN-02/evidence.md"])
        page = pages[self.records / "PLAN-07/evidence.md"]
        links = page.split("## Teaching links")[1].split("\n## ")[0]
        self.assertNotIn("| ACT@LAB-07", links)
        self.assertIn("| CHECK@LAB-07", links)
        self.assertIn("capture Ana’s switch to B", pages[self.records / "PLAN-07/evidence.md"])

    def test_partial_mapping_and_unspecified_help(self):
        plans = unchanged_plans()
        plan = plans["persistence"]
        checks = {check["id"]: check for check in plan["checks"]}
        checks["CHECK@LAB-03//EX-02//recovery-demo"]["guidance"] = "unknown"
        for op in checks["CHECK@LAB-03//EX-04//mount-demo"]["operations"]:
            op["assesses"] = dict(knowledge=dict(apply=["CONCEPT@TOPIC:containers/storage//named-volume"]))
        page = views(plans, self.root)[self.records / "PLAN-03/evidence.md"]
        self.assertIn("| CHECK@LAB-03//EX-02//recovery-demo | Demonstration (unknown) |", page)
        row = next(line for line in page.splitlines() if line.startswith("| CHECK@LAB-03//EX-04//mount-demo | Demonstration"))
        self.assertIn("CONCEPT@TOPIC:containers/storage//named-volume", row)
        self.assertNotIn("LVL@", row)

    def test_topic_evidence_and_gaps(self):
        plans = unchanged_plans()
        plan = plans["persistence"]
        plan["reviewed-items"] = ["CONCEPT@TOPIC:containers/storage//container-writable-layer"]
        evidence = CourseEvidence(plans)
        item, = plan["reviewed-items"]
        self.assertEqual(evidence.coverage(plan, item, "introduce"), "mapped")
        self.assertEqual(evidence.coverage(plan, item, "assessment"), "gap")
        self.assertEqual(evidence.coverage(plan, "CONCEPT@TOPIC:containers/storage//bind-mount", "practice"), "unknown")
        self.assertEqual(evidence.teaching_minutes(plan), 190)
        self.assertEqual(evidence.teaching_minutes(plans["count"]), 190)
        plan["reviewed-items"] = ["CONCEPT@TOPIC:database//unknown"]
        with self.assertRaisesRegex(ValueError, "CONCEPT@TOPIC:database reference"):
            views(plans, self.root)

    def test_staging_exercise_and_checks(self):
        plans = unchanged_plans()
        plan = plans["staging"]
        self.assertEqual([
            (step["id"], step["minutes"], step.get("exercise"))
            for step in plan["activities"]
        ], [
            ("ACT@LAB-04//EX-01//verify-build", 35, "EX@LAB-04//EX-01"),
            ("ACT@LAB-04//EX-02//probe", 35, "EX@LAB-04//EX-02"),
            ("ACT@LAB-04//EX-03//retest", 30, "EX@LAB-04//EX-03"),
        ])
        self.assertEqual(load_competencies()["checks"]["staging"], {
            "CHECK@LAB-04//EX-01//build-demo": ["Proposed", "Sample"], "CHECK@LAB-04//EX-03//route-demo": ["Proposed", "Sample"]})
        self.assertEqual({
            check["id"]: (check["checkpoint"], sorted(check_targets(check)[1]), check["guidance"])
            for check in plan["checks"]
        }, {
            "CHECK@LAB-04//EX-01//build-demo": ("EX@LAB-04//EX-01", ["LVL@CMP:run-known-revision//identify-checkout/basic", "LVL@CMP:verify-deployment//compare-release/basic"], "guided"),
            "CHECK@LAB-04//EX-03//route-demo": ("EX@LAB-04//EX-03", ["LVL@CMP:localize-reachability-failure//verify-route/basic", "LVL@CMP:trace-behavior//correlate-response/basic"], "guided"),
        })
        page = views(plans, self.root)[self.records / "PLAN-04/activities.md"]
        self.assertEqual(page.count("(brief.md#exlab-04ex-02)"), 1)

    def test_networking_across_weeks(self):
        evidence = CourseEvidence(unchanged_plans())
        item = "PRIN@TOPIC:networking//loopback-only-publication"
        self.assertNotIn(("PLAN-03", item, "assessment"), evidence.mapped)
        self.assertIn(("PLAN-04", item, "assessment"), evidence.mapped)
        sources = {row.source for row in evidence.teaching["PLAN-04"] if item in row.refs}
        self.assertTrue({"ACT@LAB-04//EX-02//probe", "ACT@LAB-04//EX-03//retest",
                         "CHECK@LAB-04//EX-03//route-demo"} <= sources)
        self.assertEqual(evidence.teaching_minutes(evidence.plans["staging"]), 100)

    def test_shared_topics_and_repeated_teaching(self):
        folder = self.records / self.draft_id
        write_draft(folder)
        self.assertNotIn("introduce", load_plans(self.root)[self.draft_id]["lecture"])
        with (folder / "plan.ncl").open("a") as source:
            source.write('& { lecture = { introduce = [(import "../../../registry.ncl").concepts.named-volume] } }\n')
        evidence = CourseEvidence(load_plans(self.root))
        item = "CONCEPT@TOPIC:containers/storage//named-volume"
        self.assertIn((self.draft_id, item, "introduce"), evidence.mapped)
        self.assertIn(("PLAN-03", item, "practice"), evidence.mapped)
        self.assertEqual(evidence.teaching_minutes(evidence.plans["persistence"]), 190)

    def test_missing_check_classification(self):
        plans = unchanged_plans()
        data = load_competencies()
        del data["checks"]["persistence"]["CHECK@LAB-03//EX-04//mount-demo"]
        with self.assertRaisesRegex(ValueError, "Classify every check in persistence"):
            model(plans, plans["count"], data)

    def test_wiki_membership_and_readings_are_context_only(self):
        members = topic_memberships()
        port = "CONCEPT@TOPIC:networking//published-port"
        for topic in ("TOPIC:networking", "TOPIC:containers/storage"):
            self.assertEqual(members[topic].count(port), 1)
        plans = load_plans(self.root)
        self.assertNotIn("readings", plans["setup"])
        before = CourseEvidence(plans)
        path = self.records / "PLAN-01/plan.ncl"
        path.write_text('let r = import "../../../registry.ncl" in ' + path.read_text()
                        + '& {readings = [r.topics."containers/storage", r.examples.data-loss-after-redeployment]}')
        updated = load_plans(self.root)
        self.assertEqual(updated["setup"]["readings"], [
            dict(id="TOPIC:containers/storage", title="Where containers store data", page="containers/storage.md"),
            dict(id="EXAMPLE:data-loss-after-redeployment", title="Data loss after redeployment",
                 page="examples/data-loss-after-redeployment.md"),
        ])
        pages = views(updated, self.root)
        after = CourseEvidence(updated)
        self.assertEqual(before.mapped, after.mapped)
        self.assertEqual(before.teaching, after.teaching)
        page = pages[path.with_name("README.md")]
        self.assertIn("[Where containers store data](../../../../wiki/containers/storage.md), "
                      "[Data loss after redeployment](../../../../wiki/examples/data-loss-after-redeployment.md)", page)

    def test_readings_keep_canonical_metadata_until_export(self):
        path = self.root / "probe.ncl"
        path.write_text('''
            let r = import "../registry.ncl" in
            let plan = {
              readings = [
                r.topics.database & { private = "Instructor notes" },
                std.record.update "title" "Spoof" r.examples.meal-counts,
              ]
            } | (import "plan.ncl") in
            {
              topic = (std.array.at 0 plan.readings).article.title,
              has-body = std.record.has_field "body" (std.array.at 1 plan.readings),
              links = plan.readings,
            }
        ''')
        result = export_nickel(path)
        self.assertEqual(result["topic"], result["links"][0]["title"])
        self.assertTrue(result["has-body"])
        self.assertNotEqual(result["links"][1]["title"], "Spoof")
        for entry in result["links"]:
            self.assertEqual(set(entry), {"id", "title", "page"})

    def test_reading_contract_rejects_invalid_records(self):
        path = self.root / "probe.ncl"
        for ref in [
            "r.topics.database.id", "r.concepts.composite-key", "r.tools.git", "r.competencies.prepare-change",
            'std.record.update "id" "TOPIC:missing" r.topics.database',
            'std.record.update "id" "EXAMPLE:missing" r.examples.meal-counts',
            "r.topics.database, r.topics.database",
        ]:
            with self.subTest(ref=ref), self.assertRaises(ValueError):
                path.write_text('let r = import "../registry.ncl" in { readings = [' + ref + '] }')
                export_nickel(path, self.root / "plan.ncl")

    def test_invalid_wiki_readings(self):
        plans = unchanged_plans()
        for ref in ("TOPIC:missing", "EXAMPLE:missing", "CONCEPT@TOPIC:networking//published-port"):
            plans["setup"]["readings"] = [ref]
            with self.subTest(ref=ref), self.assertRaisesRegex(ValueError, "Invalid wiki readings"):
                validate(plans)

    def test_invalid_teaching_links(self):
        loaded = unchanged_plans()
        for group, field, value, error in [
            ("lecture", "introduce", ["CONCEPT@TOPIC:database//unknown"], "CONCEPT@TOPIC:database reference"),
            ("lecture-step", "teaching", {"PRIN@TOPIC:database//unknown": "guided"}, "PRIN@TOPIC:database reference"),
            ("lecture-step", "teaching", {"CONCEPT@TOPIC:containers/storage//named-volume": "graded"}, "teaching role"),
            ("lecture-step", "teaching", {"OP@LAB-07//EX-01//ACT:start//missing": "guided"}, "teaching item"),
            ("checks", "guidance", "graded", "Invalid solution"),
            ("solution", "assesses", dict(levels=["CMP:missing"]), "Invalid levels"),
            ("solution", "knowledge", [{"item": "CONCEPT@TOPIC:containers/storage//named-volume",
                                        "actions": ["apply"]}] * 2, "Invalid solution operation"),
            ("activities", "minutes", 16, "activity minutes"),
        ]:
            with self.subTest(group=group, value=value):
                plans = deepcopy(loaded)
                if group == "lecture-step":
                    record = plans["persistence"]["lecture"]["activities"][0]
                elif group == "solution":
                    record = plans["persistence"]["checks"][0]["operations"][0]
                else:
                    records = plans["persistence"][group]
                    record = records if group == "lecture" else records[0]
                record[field] = value
                with self.assertRaisesRegex(ValueError, error):
                    views(plans, self.root)
