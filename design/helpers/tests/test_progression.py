"""Keep course expectations independent of what a particular week happens to cover."""
import unittest

from plans import HELPERS, check_levels, export_nickel
from render.progression import progression, weekly_outcomes


class ProgressionTests(unittest.TestCase):
    def setUp(self):
        self.step = export_nickel(HELPERS / "fixtures/operation-levels.ncl")
        self.owner = "CMP:inspect-stored-state"
        self.record = export_nickel(HELPERS.parent / "competencies/cmp/inspect-stored-state.ncl")
        self.rows = self.record["indicators"]["compare-rows"]
        self.rows["expectations"].update(minimum="basic", target="intermediate")
        self.basic = self.rows["levels"]["basic"]["id"]
        self.intermediate = self.rows["levels"]["intermediate"]["id"]
        self.check = {"id": "lookup", "assesses": [self.basic], "guidance": "guided"}
        self.plan = dict(id="PLAN-07", week=7, lecture=dict(activities=[self.step]), checks=[self.check])

    def report(self):
        return progression({"count": self.plan}, {self.owner: self.record})

    def test_only_student_practice_generates_weekly_outcomes(self):
        self.check["assesses"] = [self.intermediate]
        page = "\n".join(weekly_outcomes(self.plan))
        self.assertIn(self.rows["action"], page)
        self.assertIn("| Basic | Guided |", page)
        self.assertIn(self.step["operations"][1]["action"], page)
        self.assertNotIn("Intermediate", page)
        self.assertNotIn(self.step["operations"][0]["action"], page)
        self.assertNotIn(self.step["operations"][2]["action"], page)
        self.step["operations"][1]["practises"] = [self.owner]
        self.assertIn("No practice mapped", "\n".join(weekly_outcomes(self.plan)))

    def test_requirements_and_prompts_cannot_supply_missing_practice(self):
        text = self.report()
        for phrase in ("Introduces basic", "Practises basic (guided)", "Requires intermediate",
                       "Checks basic (guided)", "No intermediate practice mapped",
                       "No independent basic check mapped", "check-other-poll · Requires"):
            self.assertIn(phrase, text)
        self.check["guidance"] = "independent"
        self.step["operations"][1]["practises"].append(self.intermediate)
        text = self.report()
        self.assertNotIn("No intermediate practice mapped", text)
        self.assertNotIn("No independent basic check mapped", text)
        self.assertNotIn("check-other-poll · Requires", text)

    def test_unknown_and_reviewed_absence_are_distinct(self):
        self.check.pop("assesses")
        self.assertIn("lookup · Assessment levels unknown", self.report())
        self.assertIn("unresolved", check_levels(self.check))
        self.check["assesses"] = []
        self.assertNotIn("lookup · Assessment levels unknown", self.report())
        self.assertIn("No individual proficiency evidence", check_levels(self.check))

    def test_unsupported_check_and_pending_expectations(self):
        self.check["assesses"] = [self.intermediate]
        self.rows["expectations"].update(minimum="pending", target="pending")
        text = self.report()
        self.assertIn("lookup · Checks " + self.intermediate, text)
        self.assertNotIn("No intermediate practice mapped", text)
        self.assertNotIn("No independent basic check mapped", text)
