"""Regression checks for the tool exposure review."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from plans import PLANS, load_plans
from render_competencies import load_competencies
from render_tools import coverage, generate, Use, inventory, render


class ToolTests(unittest.TestCase):
    def setUp(self):
        self.pilot = load_plans()["count"]
        self.data = load_competencies()
        self.profiles = self.data["pilot"]
        self.tools = inventory()
        self.quiz = next(c for c in self.pilot["checks"] if c["id"] == "quiz")

    def collect(self):
        return coverage(self.pilot, self.profiles, self.tools)

    def test_selected_tools_and_checks(self):
        uses, unknown = self.collect()
        self.assertEqual(unknown, {"Staff supply"})
        self.assertIn(Use("Practised", "TOOL-001", "EX-006/join", "guided", "OP-001"), uses)
        self.assertIn(Use("Practised", "TOOL-001", "EX-006/inspect", "independent", "OP-001"), uses)
        self.assertCountEqual([(u.tool, u.source) for u in uses if u.category == "Individual practical"],
                         [("TOOL-001", "filter-demo"), ("TOOL-024", "repeat-demo"),
                          ("TOOL-001", "replay-demo"), ("TOOL-024", "replay-demo")])
        self.assertFalse(any(u.category == "Quiz" for u in uses))
        self.assertEqual([u.source for u in uses if u.category == "Demonstrated"],
                         ["lecture", "keys", "lookup", "group"])
        practice = {u.tool for u in uses if u.category == "Practised"}
        self.assertTrue({"TOOL-009", "TOOL-001", "TOOL-024"} <= practice)
        self.assertTrue({"TOOL-027", "TOOL-007", "TOOL-003"}.isdisjoint(practice))

    def test_missing_selection(self):
        del self.pilot["operation_tools"]["OP-007"]
        uses, unknown = self.collect()
        self.assertEqual(unknown, {"Staff supply", "Practised", "Assumed"})
        self.assertEqual({u.operation for u in uses if not u.tool}, {"OP-007"})

    def test_independent_categories(self):
        self.pilot["lecture"] = dict(mentioned_tools=["TOOL-001"], demonstrated_tools=[])
        self.quiz["tested_tools"] = ["TOOL-003"]
        uses, unknown = self.collect()
        self.assertEqual(unknown, {"Staff supply"})
        self.assertIn(Use("Mentioned", "TOOL-001", "lecture"), uses)
        self.assertFalse(any(u.category == "Demonstrated" for u in uses))
        self.assertIn(Use("Quiz", "TOOL-003", "quiz", "Proposed, guidance unknown"), uses)
        del self.quiz["tested_tools"]
        self.assertIn("Quiz", self.collect()[1])

    def week(self, number, roles=(), kind=None):
        key = f"week{number}"
        plan = dict(week=number, key=key, id=f"PLAN-{number:03}", staff_tools=["TOOL-006"],
                    lecture=dict(mentioned_tools=[], demonstrated_tools=[]),
                    activities=[], checks=[])
        for i, role in enumerate(roles):
            plan["activities"].append(dict(id=f"step{i}", teaching={"OP-001": role},
                                           operation_tools={"OP-001": "TOOL-005"}))
        if kind:
            plan["checks"].append(dict(id="verify", tested_tools=["TOOL-005"]))
            self.data["checks"][key] = {"verify": ["Proposed", kind]}
        return plan

    def test_mixed_weeks(self):
        first = self.week(1, ["introduce"], "Quiz")
        first["lecture"]["mentioned_tools"] = ["TOOL-001", "TOOL-005"]
        second = self.week(2, ["assume", "guided"], "Sample")
        second["checks"][0]["checkpoint"] = "step1"
        third = self.week(3)
        del third["activities"], third["checks"]
        last = self.week(4, ["assume", "independent"], "Quiz")
        last["lecture"]["mentioned_tools"] = ["TOOL-006"]
        result = render({p["key"]: p for p in (last, second, first, third)}, self.data)
        self.assertIn("PLAN-001/plan.ncl) | 2 | pgAdmin, psql | — | Browser", result)
        self.assertIn("PLAN-002/plan.ncl) | 0 | — | pgAdmin |", result)
        self.assertIn("PLAN-004/plan.ncl) | ? | Browser | pgAdmin, ? |", result)
        self.assertIn("W1 · verify](../plans/plan/PLAN-001/plan.ncl) — pgAdmin (Quiz). No prior practice", result)
        self.assertIn("pgAdmin (Assumed). No prior practice", result)
        self.assertEqual(result.count("No prior practice"), 2)
        self.assertNotIn("Prior practice unknown", result)
        self.assertIn("W2 · verify](../plans/plan/PLAN-002/plan.ncl) — Individual practical", result)
        self.assertIn("[W2](#tool-005), [W4](#tool-005) | 3 |", result)
        self.assertIn("[W1](#tool-001) | ? | 1 |", result)
        self.assertIn("W1 · staff_tools", result)

    def test_checkpoint_precedes_later_practice(self):
        first = self.week(1)
        del first["activities"]
        second = self.week(2, ["introduce", "guided"], "Sample")
        second["checks"][0]["checkpoint"] = "step0"
        result = render({"week1": first, "week2": second}, self.data)
        self.assertIn("pgAdmin (Individual practical). Prior practice unknown", result)
        del self.data["checks"]["week2"]
        with self.assertRaisesRegex(ValueError, "Check IDs"):
            render({"week2": second}, self.data)

    def test_unanchored_quiz_and_empty_review(self):
        first = self.week(1, ["guided"], "Quiz")
        second = self.week(2)
        result = render({"week1": first, "week2": second}, self.data)
        self.assertIn("pgAdmin (Quiz). No prior practice", result)
        self.assertIn("PLAN-002/plan.ncl) | 0 | — | — | Browser | — | — | — | — | — | — |", result)
        del first["checks"][0]["tested_tools"]
        result = render({"week1": first}, self.data)
        self.assertIn("Tested tools unknown (Quiz)", result)
        self.assertIn("PLAN-001/plan.ncl) | 1 + ? |", result)

    def test_schedule_and_links(self):
        plans = load_plans()
        result = render(plans, self.data, PLANS)
        for plan in plans.values():
            self.assertIn(f"| [{plan['week']}](../plans/plan/{plan['id']}/plan.ncl)", result)
        for ref in self.tools:
            self.assertEqual(result.count(f"../tools/tool/{ref}.md"), 1)
        self.assertIn("[W7](#tool-005)", result)
        self.assertIn("### TOOL-005", result)
        self.assertRegex(result, r"W7 · lookup\]\(../../lectures/lecture-07/session.ncl#L[0-9]+\)")
        self.assertRegex(result, r"W3 · recover\]\(../plans/plan/PLAN-003/README.md#instructor-guide\) — Practised · OP-012 · guided")
        del plans["persistence"]["operation_tools"]["OP-012"]
        self.assertIn("Missing tool selection for OP-012", render(plans, self.data, PLANS))
        self.assertRegex(result, r"W7 · EX-006/join\]\(../exercises/ex/EX-006.md\) — Practised · OP-001 · guided")

    def test_invalid_references(self):
        for op, tool in [("OP-001", "TOOL-999"), ("OP-001", "TOOL-006"),
                         ("OP-999", "TOOL-005")]:
            with self.subTest(op=op, tool=tool), self.assertRaises(ValueError):
                pilot = load_plans()["count"]
                pilot["operation_tools"][op] = tool
                coverage(pilot, self.profiles, self.tools)
        self.quiz["tested_tools"] = ["TOOL-999"]
        with self.assertRaises(ValueError):
            self.collect()

    def test_drift(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "tools.md"
            generate(path, False)
            generate(path, True)
            path.write_text("obsolete")
            with self.assertRaisesRegex(ValueError, "Stale"):
                generate(path, True)
            self.assertEqual(path.read_text(), "obsolete")


if __name__ == "__main__":
    unittest.main()
