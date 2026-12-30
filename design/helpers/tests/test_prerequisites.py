"""Exercise prerequisite evidence without a private checkout."""
import unittest

from labs import load_lab
from plans import HELPERS, entry_requirements
from exercise_trace import trace


ITEM = "CONCEPT@TOPIC:database//composite-key"


class PrerequisiteTests(unittest.TestCase):
    def setUp(self):
        index = load_lab(HELPERS / "fixtures/lab-07")
        self.labs = {7: index}
        self.lab = index["LAB-07"]
        self.plan = {"week": 7, "lab": {}, "reviewed-items": [ITEM]}
        self.plans = {i: {"week": i, "reviewed-items": [ITEM]} for i in range(1, 7)}
        self.plans[7] = self.plan

    def entry(self):
        return next(row for row in trace(self.plans, self.labs) if row[1].role == "entry")

    def test_assumption_stack_and_unscheduled_proposal_give_no_credit(self):
        self.labs[7]["EX@LAB-07//EX-99"] = {"activities": [{"operations": [{"practises": dict(knowledge=dict(apply=[ITEM])), "role": "guided"}]}]}
        self.plan["lecture"] = {"focus": "Composite keys", "mentioned-tools": ["TOOL@TOPIC:backend//fastapi"]}
        item, use, status, events = self.entry()
        self.assertEqual((item, use.source, use.order, status), (ITEM, "EX@LAB-07//EX-03", 3, "Missing"))
        self.assertEqual([e.role for e in events], ["assume"])
        self.assertFalse(any(row[0].startswith("TOOL@") for row in trace(self.plans, self.labs)))
        del self.plans[2]["reviewed-items"]
        self.assertEqual(self.entry()[2], "Unknown")

    def test_unavailable_earlier_lab_leaves_unknown(self):
        self.plans[6]["lab"] = {}
        self.assertEqual(self.entry()[2], "Unknown")

    def test_draft_before_implemented_exercise(self):
        self.labs[7]["EX@LAB-07//EX-01"] = {
            "draft": True,
            "activities": [{"id": "demo", "operations": [{"id": "show", "introduces": dict(knowledge=[ITEM])}]}],
        }
        _, use, status, events = self.entry()
        self.assertEqual((use.order, status), (2, "Missing"))
        self.assertEqual(events[0].source, "ACT@LAB-07//EX-01//demo")

    def test_sibling_exercise_cannot_supply_required_learning(self):
        op = self.labs[7]["ACT@LAB-07//EX-01//trace"]["operations"][0]
        op.update(practises=dict(knowledge=dict(apply=[ITEM])), role="independent")
        self.assertEqual(self.entry()[2], "Missing")
        self.lab["exercises"] = dict(reversed(self.lab["exercises"].items()))
        _, use, status, events = self.entry()
        self.assertEqual((use.order, status), (3, "Missing"))
        self.assertIn(("ACT@LAB-07//EX-01//trace", "independent"), [(e.source, e.guidance) for e in events])
        del self.plans[6]["reviewed-items"]
        self.assertEqual(self.entry()[2], "Unknown")

    def test_checks_sample_only_explicit_items_and_never_teach(self):
        self.plan["checks"] = [
            {"id": "query", "kind": "Demonstration", "operations": [{"requires": {}, "assesses": dict(levels=["LVL@CMP:inspect-stored-state//compare-rows/basic"])}]},
            {"id": "key", "kind": "OralExplanation", "guidance": "guided",
             "operations": [{"requires": {}, "assesses": {"knowledge": {"explain": [ITEM]}}}],
             "checkpoint": "EX@LAB-07//EX-03"},
        ]
        _, _, status, events = self.entry()
        self.assertEqual(status, "Missing")
        self.assertEqual(events[-1], (7, 4, "key", "assessment", "guided", "", 0))
        self.assertNotIn("query", [e.source for e in events])
        self.plans[6]["lecture"] = {"activities": [{"id": "keys", "teaching": {ITEM: "introduce"}}]}
        self.assertEqual(self.entry()[2], "Covered")
        self.assertIn("W6 #1 · ACT@PLAN-06//keys", self.entry()[3][0].describe())

    def test_entry_learning_is_derived_in_order(self):
        level = "LVL@CMP:inspect-stored-state//compare-rows/basic"
        first = {"operations": [{"requires": {}, "introduces": dict(knowledge=[ITEM])}, {"requires": dict(knowledge=dict(apply=[ITEM])), "role": "guided", "practises": dict(levels=[level])}]}
        second = {"operations": [{"practises": {}, "requires": dict(levels=[level], knowledge=dict(apply=["PRIN@TOPIC:database//latest-accepted-update"]))}]}
        self.assertEqual(entry_requirements([first]), [])
        self.assertEqual(entry_requirements([second]), [level, "PRIN@TOPIC:database//latest-accepted-update"])
        self.assertEqual(entry_requirements([first, second]), ["PRIN@TOPIC:database//latest-accepted-update"])
        first["operations"].reverse()
        self.assertEqual(entry_requirements([first, second]), [ITEM, "PRIN@TOPIC:database//latest-accepted-update"])

    def test_local_order_and_learning_roles(self):
        step = self.labs[7]["ACT@LAB-07//EX-03//inspect"]
        op = step["operations"][0]
        step["operations"] = [dict(op, introduces=dict(levels=["LVL@CMP:inspect-stored-state//compare-rows/intermediate"])), dict(op, requires=dict(levels=["LVL@CMP:inspect-stored-state//compare-rows/intermediate"]))]
        def requirement():
            return next(row for row in trace(self.plans, self.labs) if row[0] == "LVL@CMP:inspect-stored-state//compare-rows/intermediate")
        self.assertEqual(requirement()[2], "Covered")
        self.assertEqual(requirement()[1].operation, "OP@LAB-07//EX-03//ACT:inspect//run-poll-query")
        self.assertEqual(requirement()[1].operation_index, 2)
        step["operations"].reverse()
        self.assertTrue(requirement()[2].startswith("Late"))
        self.assertIn("OP@LAB-07//EX-03//ACT:inspect//run-poll-query · assume", " ".join(e.describe() for e in requirement()[3]))

    def test_first_activity_cannot_supply_its_own_entry_requirement(self):
        step = self.labs[7]["ACT@LAB-07//EX-03//predict"]
        step["operations"].append(dict(id="use-key", requires={}, practises=dict(knowledge=dict(apply=[ITEM])), role="practise"))
        self.assertEqual(self.entry()[2], "Late")
        self.assertTrue(any(e.guidance == "guidance unknown" for e in self.entry()[3]))


if __name__ == "__main__":
    unittest.main()
