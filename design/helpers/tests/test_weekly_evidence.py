"""Check evidence resolution from the weekly plan."""
import unittest

from course_coverage import scheduled_events, weekly_events
from plans import wiki_readings

ITEM = "CMP:run-known-revision"


class WeeklyEvidenceTests(unittest.TestCase):
    def setUp(self):
        self.plan = dict(id="PLAN-01", week=1)

    def test_scheduled_operations_and_checks_survive_supplemental_evidence(self):
        op = dict(id="run", role="guided", competencies=["LVL@CMP:run-known-revision//start-and-check/basic"])
        self.plan["lecture"] = dict(activities=[dict(id="start", operations=[op])])
        self.plan["checks"] = [dict(id="demo", operations=[
            dict(id="verify", competencies=["LVL@CMP:run-known-revision//start-and-check/basic"])])]
        for field in ("practice-evidence", "swp-evidence", "exam-evidence"):
            self.plan[field] = [dict(item=ITEM, role="practise", evidence="planned")]
        events = weekly_events(self.plan)
        self.assertEqual(events[:2], list(scheduled_events(self.plan)))
        self.assertEqual(events[0].at["operation"], "run")
        self.assertEqual(events[1].at["check"], "demo")
        self.assertEqual([event.at["location"] for event in events[2:]],
                         ["lab", "software-project", "exam"])

    def test_weekly_practice_requires_a_known_target(self):
        action = dict(item=ITEM, role="practise", evidence="planned")
        self.plan["practice-evidence"] = [action]
        event, = weekly_events(self.plan)
        self.assertEqual(event.item, ITEM)
        action["item"] = "CMP:missing"
        with self.assertRaisesRegex(ValueError, "Unknown evidence item"):
            weekly_events(self.plan)

    def test_supplemental_evidence_cannot_create_checks(self):
        for field in ("practice-evidence", "swp-evidence", "exam-evidence"):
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
