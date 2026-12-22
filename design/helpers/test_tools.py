"""Regression checks for the tool exposure pilot."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from plans import load_plans
from render_competencies import load_competencies
from render_tools import coverage, generate, history, inventory, render


class ToolTests(unittest.TestCase):
    def setUp(self):
        self.pilot = load_plans()["count"]
        self.profiles = load_competencies()["pilot"]
        self.tools = inventory()
        self.quiz = next(c for c in self.pilot["checks"] if c["id"] == "quiz")

    def collect(self):
        return coverage(self.pilot, self.profiles, self.tools)

    def test_selected_tools_and_checks(self):
        evidence, unknown, unmapped = self.collect()
        self.assertIn("join", evidence["Practised"]["TOOL-005"])
        self.assertNotIn("TOOL-001", evidence["Practised"])
        self.assertEqual(evidence["Individual practical"],
                         {"TOOL-004": ["filter-demo"], "TOOL-005": ["repeat-demo"]})
        self.assertFalse(evidence["Quiz"])
        self.assertFalse(unknown)
        self.assertFalse(unmapped)
        self.assertEqual(evidence["Demonstrated"]["TOOL-005"], ["lecture", "keys", "lookup", "group"])
        self.assertIn("trace", evidence["Practised"]["TOOL-009"])
        self.assertIn("filter", evidence["Practised"]["TOOL-010"])
        self.assertEqual(evidence["Practised"]["TOOL-027"], ["deploy"])
        self.assertNotIn("TOOL-007", evidence["Practised"])

    def test_missing_selection(self):
        del self.pilot["operation_tools"]["OP-007"]
        _, unknown, unmapped = self.collect()
        self.assertEqual(unknown, {"Practised"})
        self.assertEqual(unmapped, {"OP-007"})

    def test_independent_categories(self):
        self.pilot["lecture"] = dict(mentioned_tools=["TOOL-001"], demonstrated_tools=[])
        self.quiz["tested_tools"] = ["TOOL-003"]
        evidence, unknown, _ = self.collect()
        self.assertFalse(unknown)
        self.assertEqual(evidence["Mentioned"], {"TOOL-001": ["lecture"]})
        self.assertFalse(evidence["Demonstrated"])
        self.assertEqual(evidence["Quiz"], {"TOOL-003": ["quiz"]})
        del self.quiz["tested_tools"]
        self.assertIn("Quiz", self.collect()[1])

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

    def test_prior_evidence(self):
        current = {"TOOL-001", "TOOL-005"}
        self.assertEqual(history(current, []), (current, set()))
        self.assertEqual(history(current, [None]), (None, set()))
        self.assertEqual(history(current, [None, self.collect()]), (None, {"TOOL-005"}))

    def test_schedule_and_links(self):
        result = render(self.pilot, self.profiles)
        for ref in self.tools:
            self.assertEqual(result.count(f"../tools/tool/{ref}.md"), 1)
        self.assertIn("[W7](#tool-005)", result)
        self.assertIn("### TOOL-005", result)
        self.assertIn("| ? | ? | — | OpenObserve, pgAdmin |", result)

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
