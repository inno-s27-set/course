"""Check evidence resolution from the weekly plan."""
from collections import Counter
import unittest

from course_coverage import normalize, scheduled_events, weekly_events
from plans import CURRICULUM, export_nickel, load_plans, wiki_readings

ITEM = "CMP:run-known-revision"


class WeeklyEvidenceTests(unittest.TestCase):
    def setUp(self):
        self.plan = dict(id="PLAN-01", week=1)

    def test_scheduled_operations_and_checks_survive_supplemental_evidence(self):
        op = dict(id="run", role="guided", requires={}, practises=dict(levels=["LVL@CMP:run-known-revision//start-and-check/basic"]))
        self.plan["lecture"] = dict(activities=[dict(id="start", operations=[op])])
        self.plan["checks"] = [dict(id="demo", operations=[
            dict(id="verify", requires={}, assesses=dict(levels=["LVL@CMP:run-known-revision//start-and-check/basic"]))])]
        for field in ("practice-evidence", "exam-evidence"):
            self.plan[field] = [dict(item=ITEM, role="practise", evidence="planned")]
        events = weekly_events(self.plan)
        self.assertEqual(events[:2], list(scheduled_events(self.plan)))
        self.assertEqual(events[0].at["operation"], "run")
        self.assertEqual(events[1].at["check"], "demo")
        self.assertEqual([event.at["location"] for event in events[2:]],
                         ["lab", "exam"])

    def test_weekly_practice_requires_a_known_target(self):
        action = dict(item=ITEM, role="practise", evidence="planned")
        self.plan["practice-evidence"] = [action]
        event, = weekly_events(self.plan)
        self.assertEqual(event.item, ITEM)
        action["item"] = "CMP:missing"
        with self.assertRaisesRegex(ValueError, "Unknown evidence item"):
            weekly_events(self.plan)

    def test_supplemental_evidence_cannot_create_checks(self):
        for field in ("practice-evidence", "exam-evidence"):
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, "Only exercises"):
                weekly_events({**self.plan, field: [dict(item=ITEM, role="check", evidence="planned")]})

    def test_reading_metadata_requires_an_assignment_and_supplies_no_credit(self):
        ref = next(iter(wiki_readings()))
        self.plan["reading-evidence"] = [
            dict(assignment=ref, passage="Opening paragraph", completion="before-lab")
        ]
        with self.assertRaisesRegex(ValueError, "assignment"):
            weekly_events(self.plan)
        self.plan["readings"] = [wiki_readings()[ref]]
        self.assertEqual(weekly_events(self.plan), [])

class ScheduledToolTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.plans = {plan["week"]: plan for plan in load_plans().values()}

    def test_software_project_evidence_is_resolved_by_plan_key(self):
        plan = self.plans[1]
        self.assertNotIn("swp-evidence", plan)
        events = [e for e in weekly_events(plan) if e.at["location"] == "software-project"]
        self.assertEqual([e.item for e in events], [ITEM, "TOOL@TOPIC:integration//github"])
        self.assertEqual(events[0].source, "external.md#runnable-foundation")

    def test_project_citations_link_to_local_summaries(self):
        guide = (CURRICULUM.parent / "external.md").read_text()
        sections = {"external.md#" + line[4:].lower().replace(" ", "-")
                    for line in guide.splitlines() if line.startswith("### ")}
        evidence = export_nickel(CURRICULUM / "swp-evidence.ncl")
        for rows in evidence.values():
            for row in rows:
                self.assertIn(row["source"], sections)

    def test_all_project_citations_reach_their_scheduled_week(self):
        evidence = export_nickel(CURRICULUM / "swp-evidence.ncl")
        self.assertLessEqual(evidence.keys(), {p["key"] for p in self.plans.values()})
        for plan in self.plans.values():
            events = weekly_events(plan)
            self.assertCountEqual(
                [(e.item, e.source) for e in events if e.at["location"] == "software-project"],
                [(row["item"], row["source"]) for row in evidence.get(plan["key"], [])],
                plan["id"])

    def test_activity_tools_are_classified(self):
        for plan in self.plans.values():
            for step in plan.get("lecture", {}).get("activities", []) + plan.get("activities", []):
                for op in step.get("operations", []):
                    self.assertNotIn("tools", op)

    def test_guided_procedures_belong_to_their_operations(self):
        self.assertNotIn("practice-evidence", self.plans[1])
        self.assertEqual([row["item"] for row in self.plans[2]["practice-evidence"]],
                         ["CMP:communicate-evidence"])
        actual = [
            (event.at["operation"].split("//")[-1], event.item.split("//")[-1],
             event.at["level"].split("//")[-1], event.guidance)
            for event in scheduled_events(self.plans[2])
            if event.role == "practise" and event.item.startswith("TOOL@")
        ]
        self.assertCountEqual(actual, [
            ("baseline", "browser", "follow-links/basic", "guided"),
            ("trace", "git", "check-reversal/basic", "guided"),
            ("trace", "browser", "follow-links/basic", "guided"),
            ("review", "git", "stage-edits/basic", "guided"),
            ("review", "github", "review-pull-request/basic", "guided"),
            ("review", "github-actions", "read-actions/basic", "guided"),
            ("staging", "browser", "follow-links/basic", "guided"),
        ])
        probe, = [event for event in scheduled_events(self.plans[1])
                  if event.item.endswith("//docker") and event.at.get("activity") == "checkout"]
        self.assertEqual((probe.role, probe.at["relationship"], probe.at["level"]),
                         ("practise", "practises", "LVL@CMP:run-known-revision//read-docker-version/basic"))

    def test_later_procedures_keep_their_guidance(self):
        practice = Counter(
            (week, event.item.split("//")[-1], event.guidance)
            for week in (3, 4, 7)
            for event in scheduled_events(self.plans[week])
            if event.role == "practise" and event.item.startswith("TOOL@")
        )
        self.assertEqual(practice, {
            (3, "docker-compose", "guided"): 2,
            (3, "docker", "guided"): 4,
            (4, "openobserve", "guided"): 3,
            (4, "ssh", "guided"): 1,
            (4, "curl", "guided"): 2,
            (7, "psql", "independent"): 2,
            (7, "psql", "guided"): 2,
        })

    def test_supplemental_practice_stays_at_week_end(self):
        for week, item, support in [
            (2, "CMP:communicate-evidence",
             "Example asks for the actual destination and last successful deployment revision."),
            (5, "Match response ID to application event",
             "Planned browser and documented API comparison with the same identity."),
        ]:
            event, = [normalize(e) for e in weekly_events(self.plans[week])
                      if e.role == "practise" and e.at.get("timing") == "week-end"]
            self.assertEqual((event.item, event.guidance, event.support, event.unresolved),
                             (item, "guided", support, week == 5))
