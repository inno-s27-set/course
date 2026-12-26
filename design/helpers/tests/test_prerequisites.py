"""Exercise prerequisite evidence without a private checkout."""
import unittest

from labs import load_lab
from plans import HELPERS, entry_requirements
from render.render_prerequisites import render, trace


ITEM = "CONCEPT@TOPIC:database//composite_key"


class PrerequisiteTests(unittest.TestCase):
    def setUp(self):
        index = load_lab(HELPERS / "fixtures/lab-07")
        self.labs = {7: index}
        self.lab = index["LAB-07"]
        self.plan = {"week": 7, "lab": {}, "reviewed_items": [ITEM]}
        self.plans = {i: {"week": i, "reviewed_items": [ITEM]} for i in range(1, 7)}
        self.plans[7] = self.plan

    def entry(self):
        return next(row for row in trace(self.plans, self.labs) if row[1].role == "entry")

    def test_assumption_stack_and_unscheduled_proposal_give_no_credit(self):
        self.labs[7]["EX@LAB-07//EX-99"] = {"activities": [{"teaching": {ITEM: "guided"}}]}
        self.plan["lecture"] = {"focus": "Composite keys", "mentioned_tools": ["TOOL@TOPIC:backend//fastapi"]}
        item, use, status, events = self.entry()
        self.assertEqual((item, use.source, use.order, status), (ITEM, "EX@LAB-07//EX-03", 3, "Missing"))
        self.assertEqual([e.role for e in events], ["assume"])
        self.assertNotIn("TOOL@", render(self.plans, self.labs))
        del self.plans[2]["reviewed_items"]
        self.assertEqual(self.entry()[2], "Unknown")

    def test_unavailable_earlier_lab_leaves_unknown(self):
        self.plans[6]["lab"] = {}
        self.assertEqual(self.entry()[2], "Unknown")

    def test_draft_before_implemented_exercise(self):
        self.labs[7]["EX@LAB-07//EX-01"] = {
            "draft": True,
            "activities": [{"id": "demo", "teaching": {ITEM: "introduce"}}],
        }
        _, use, status, events = self.entry()
        self.assertEqual((use.order, status), (2, "Missing"))
        self.assertEqual(events[0].source, "ACT@LAB-07//EX-01//demo")

    def test_sibling_exercise_cannot_supply_required_learning(self):
        self.labs[7]["ACT@LAB-07//EX-01//trace"]["teaching"][ITEM] = "independent"
        self.assertEqual(self.entry()[2], "Missing")
        self.lab["exercises"] = dict(reversed(self.lab["exercises"].items()))
        _, use, status, events = self.entry()
        self.assertEqual((use.order, status), (3, "Missing"))
        self.assertIn(("ACT@LAB-07//EX-01//trace", "independent"), [(e.source, e.guidance) for e in events])
        del self.plans[6]["reviewed_items"]
        self.assertEqual(self.entry()[2], "Unknown")

    def test_checks_sample_only_explicit_items_and_never_teach(self):
        self.plan["outcomes"] = [{"id": "rows", "items": [ITEM, "CMP:inspect_stored_state"]}]
        self.plan["checks"] = [
            {"id": "query", "items": ["CMP:inspect_stored_state"], "outcomes": ["rows"]},
            {"id": "key", "items": [ITEM], "outcomes": ["rows"], "guidance": "guided",
             "checkpoint": "ACT@LAB-07//EX-03//predict"},
        ]
        _, _, status, events = self.entry()
        self.assertEqual(status, "Missing")
        self.assertEqual(events[-1], (7, 3, "key", "assessment", "guided", "", 0))
        self.assertNotIn("query", [e.source for e in events])
        self.plans[6]["lecture"] = {"activities": [{"id": "keys", "teaching": {ITEM: "introduce"}}]}
        self.assertEqual(self.entry()[2], "Covered")
        self.assertIn("W6 #1 · ACT@PLAN-06//keys", render(self.plans, self.labs))

    def test_entry_learning_is_derived_in_order(self):
        first = {"operations": [{"introduces": [ITEM]}, {"requires": [ITEM], "practises": ["CMP:inspect_stored_state"]}]}
        second = {"operations": [{"requires": ["CMP:inspect_stored_state", "PRIN@TOPIC:database//latest_accepted_update"]}]}
        self.assertEqual(entry_requirements([first]), [])
        self.assertEqual(entry_requirements([second]), ["CMP:inspect_stored_state", "PRIN@TOPIC:database//latest_accepted_update"])
        self.assertEqual(entry_requirements([first, second]), ["PRIN@TOPIC:database//latest_accepted_update"])
        first["operations"].reverse()
        self.assertEqual(entry_requirements([first, second]), [ITEM, "PRIN@TOPIC:database//latest_accepted_update"])

    def test_local_order_and_learning_roles(self):
        step = self.labs[7]["ACT@LAB-07//EX-03//inspect"]
        op = step["operations"][0]
        step["operations"] = [dict(op, introduces=["CMP:inspect_stored_state"]), dict(op, requires=["CMP:inspect_stored_state"])]
        def requirement():
            return next(row for row in trace(self.plans, self.labs) if row[0] == "CMP:inspect_stored_state")
        self.assertEqual(requirement()[2], "Covered")
        self.assertEqual(requirement()[1].operation, "OP@LAB-07//EX-03//ACT:inspect//run-poll-query")
        self.assertEqual(requirement()[1].operation_index, 2)
        step["operations"].reverse()
        self.assertTrue(requirement()[2].startswith("Late"))
        self.assertIn("OP@LAB-07//EX-03//ACT:inspect//run-poll-query · assume", render(self.plans, self.labs))

    def test_first_activity_cannot_supply_its_own_entry_requirement(self):
        self.labs[7]["ACT@LAB-07//EX-03//predict"]["teaching"][ITEM] = "practise"
        self.assertEqual(self.entry()[2], "Late")
        self.assertIn("guidance unknown", render(self.plans, self.labs))


if __name__ == "__main__":
    unittest.main()
