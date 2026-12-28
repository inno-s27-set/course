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
        op = dict(id="run", role="guided", requires=[], practises=["LVL@CMP:run-known-revision//start-and-check/basic"])
        self.plan["lecture"] = dict(activities=[dict(id="start", operations=[op])])
        self.plan["checks"] = [dict(id="demo", operations=[
            dict(id="verify", requires=[], assesses=["LVL@CMP:run-known-revision//start-and-check/basic"])])]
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
        self.plan["readings"] = [ref]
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
        self.assertEqual(events[0].source, "external/swp_26/Assignment_02.md#L155-L174")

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
                    self.assertIsInstance(op["tools"], dict, op["id"])
                    self.assertIn("targeted", op["tools"], op["id"])

    def test_guided_procedures_belong_to_their_operations(self):
        self.assertNotIn("practice-evidence", self.plans[1])
        self.assertEqual([row["item"] for row in self.plans[2]["practice-evidence"]],
                         ["CMP:communicate-evidence"])
        expected = [
            (1, "terminal-and-shell", "EX-03", "capture",
             "labs/lab-01/lab/exercises/exercise-03/README.md#capture-each-run",
             "Redirect the streams and save the status before printing either file."),
            (1, "nix", "EX-01", "recover",
             "labs/lab-01/lab/exercises/exercise-01/README.md#repeat-or-recover",
             "Reactivate the locked shell in a fresh terminal."),
            (1, "python-interpreter", "EX-01", "checkout",
             "labs/lab-01/README.md#start-here",
             "Verify the selected executable and version and invoke the first case."),
            (1, "git", "EX-03", "compare",
             "labs/lab-01/lab/exercises/exercise-03/README.md#restore-the-baseline",
             "Reverse the staged patch and verify a clean checkout."),
            (2, "git", "EX-02", "trace",
             "labs/lab-02/lab/exercises/exercise-02/README.md#compare-two-commits",
             "Compare the regression with its parent and check the supplied patch in reverse."),
            (2, "github", "EX-03", "review",
             "labs/lab-02/lab/exercises/exercise-03/README.md#match-the-runs",
             "Check the PR target, observe the blocked merge and match the reviewer to the approved head."),
            (2, "github-actions", "EX-03", "review",
             "labs/lab-02/lab/exercises/exercise-03/README.md#match-the-runs",
             "Read event, ref, checkout and tally output in the branch and main push runs."),
            (2, "browser", "EX-04", "staging",
             "labs/lab-02/lab/exercises/exercise-04/README.md#verify-the-replacement",
             "Reopen both links from the list and compare destinations and visible build IDs after replacement."),
        ]
        actual = []
        for week in (1, 2):
            for event in weekly_events(self.plans[week]):
                if event.at["location"] != "lab" or event.role != "practise" or not event.item.startswith("TOOL@"):
                    continue
                self.assertEqual((event.evidence, event.guidance, event.performance),
                                 ("planned", "guided", "procedure"))
                actual.append((week, event.item.split("//")[-1], event.at["exercise"],
                               event.at["operation"].split("//")[-1], event.source, event.scope))
        self.assertCountEqual(actual, expected)
        probe, = [event for event in scheduled_events(self.plans[1])
                  if event.item.endswith("//docker") and event.at.get("activity") == "recover"]
        self.assertEqual(probe.role, "mention")

    def test_later_procedures_keep_their_guidance(self):
        practice = Counter(
            (week, event.item.split("//")[-1], event.guidance)
            for week in (3, 4, 7)
            for event in scheduled_events(self.plans[week])
            if event.role == "practise" and event.item.startswith("TOOL@")
        )
        self.assertEqual(practice, {
            (3, "docker-compose", "guided"): 10,
            (3, "curl", "guided"): 1,
            (4, "ssh", "guided"): 3,
            (4, "openobserve", "guided"): 4,
            (7, "psql", "independent"): 3,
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
