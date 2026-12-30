"""Check teaching links and topic evidence across weeks."""
from copy import deepcopy

from render.render_competencies import load_competencies, model
from render.render_scope import topic_coverage, topic_memberships, views
from plans import CURRICULUM, check_targets, load_plans, validate

from .support import PlanTestCase, unchanged_plans, write_draft


class TopicTests(PlanTestCase):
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
        page = views(plans, self.root)[CURRICULUM / "topic-coverage.md"]
        self.assertIn("[predict-latest-choice](../plans/plan/PLAN-01/evidence.md#operations-and-tools)", page)
        rows = {
            line[3:line.index(" · ")]: line for line in page.splitlines()
            if line.startswith("| [") and "PLAN-03/" in line
        }
        self.assertIn("(guided) | Gap | [predict-storage]", rows["CONCEPT@TOPIC:containers/storage//container-writable-layer"])
        self.assertNotIn("CHECK@LAB-03//EX-04//mount-demo", rows["PRIN@TOPIC:containers/storage//restart-preserves-writable-layer"])
        self.assertIn("[CHECK@LAB-03//EX-04//mount-demo]", rows["PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data"])
        self.assertIn("Unknown | Unknown | Unknown | Unknown", rows["CONCEPT@TOPIC:containers/storage//bind-mount"])
        self.assertIn("[ACT@LAB-03//EX-04//repair]", rows["CONCEPT@TOPIC:containers/storage//named-volume"])
        inspection = "\n".join(line for line in page.splitlines() if "CMP:inspect-stored-state" in line and "PLAN-07/" in line)
        for slug in ("adapt-lookup", "repeat-lookup"):
            self.assertIn(f"[ACT@LAB-07//EX-02//inspect](../plans/plan/PLAN-07/evidence.md#operations-and-tools) · OP@LAB-07//EX-02//ACT:inspect//{slug}", inspection)
        self.assertIn("[lookup]", inspection)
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
        page = views(unchanged_plans(), self.root)[CURRICULUM / "topic-coverage.md"]
        networking = page.split("](../../wiki/networking.md)", 1)[1].split("\n## ", 1)[0]
        requests = [line for line in networking.splitlines() if line.startswith("| [PRIN@TOPIC:networking//loopback-only-publication")]
        recovery = next(line for line in requests if "PLAN-03/" in line)
        staging = next(line for line in requests if "PLAN-04/" in line)
        self.assertNotIn("[CHECK@LAB-03//EX-02//recovery-demo]", recovery)
        self.assertNotIn("[CHECK@LAB-04//EX-03//route-demo]", recovery)
        for label in ("[ACT@LAB-04//EX-02//probe]", "[ACT@LAB-04//EX-03//retest]", "[CHECK@LAB-04//EX-03//route-demo]"):
            self.assertIn(label, staging)
        containers = page.split("](../../wiki/containers/storage.md)", 1)[1].split("\n## ", 1)[0]
        for section in (containers, networking):
            binding = next(line for line in section.splitlines()
                           if line.startswith("| [CONCEPT@TOPIC:networking//published-port") and "PLAN-04/" in line)
            self.assertIn("[CHECK@LAB-04//EX-03//route-demo]", binding)
        self.assertEqual(page.count("[Week 4](../plans/plan/PLAN-04/README.md) · 100 min"), 1)

    def test_shared_topics_and_repeated_teaching(self):
        folder = self.records / self.draft_id
        write_draft(folder)
        self.assertNotIn("introduce", load_plans(self.root)[self.draft_id]["lecture"])
        with (folder / "plan.ncl").open("a") as source:
            source.write('& { lecture = { introduce = ["CONCEPT@TOPIC:containers/storage//named-volume"] } }\n')
        members = {"TOPIC:containers/storage": ["CONCEPT@TOPIC:containers/storage//named-volume", "CONCEPT@TOPIC:containers/storage//container-writable-layer"], "TOPIC:networking": ["CONCEPT@TOPIC:containers/storage//named-volume", "CONCEPT@TOPIC:networking//published-port"]}
        page = topic_coverage(load_plans(self.root), members)
        self.assertEqual(page.count("[Week 3](../plans/plan/PLAN-03/README.md) · 190 min"), 1)
        self.assertEqual(page.count("[ACT@LAB-03//EX-02//recover]"), 6)
        rows = [
            line for line in page.splitlines() if line.startswith("| [CONCEPT@TOPIC:containers/storage//named-volume")
            and ("PLAN-03/" in line or f"{self.draft_id}/" in line)
        ]
        self.assertEqual(len(rows), 4)
        self.assertEqual(rows[:2], rows[2:])
        lab, lecture = rows[:2]
        self.assertIn(f"[Week {self.next_week}](../plans/plan/{self.draft_id}/README.md) | [Lecture]", lecture)
        self.assertIn("[Week 3](../plans/plan/PLAN-03/README.md)", lab)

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
        before = topic_coverage(plans, members)
        path = self.records / "PLAN-01/plan.ncl"
        path.write_text('let r = import "../../../registry.ncl" in ' + path.read_text()
                        + '& {readings = [r.topics."containers/storage".id, r.examples.data-loss-after-redeployment.id]}')
        pages = views(load_plans(self.root), self.root)
        self.assertEqual(pages[CURRICULUM / "topic-coverage.md"], before)
        for page, prefix in [(pages[CURRICULUM / "scope.md"], "../../"),
                             (pages[path.with_name("README.md")], "../../../../")]:
            self.assertIn(f"({prefix}wiki/containers/storage.md)", page)
            self.assertIn(f"({prefix}wiki/examples/data-loss-after-redeployment.md)", page)
        # Regrouping cannot change minutes or any distinct evidence row.
        ungrouped = topic_coverage(plans, {})
        def evidence(page):
            return {line for line in page.splitlines() if line.startswith(("- [Week", "| ["))
                    and not line.endswith("Unknown | Unknown | Unknown | Unknown |")}

        self.assertEqual(evidence(before), evidence(ungrouped))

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
