"""Regression checks for the curriculum review."""
import re
import unittest

from render_scope import HELPERS, activity_operations, render_pilot
from week_plans import load_weeks
from render_competencies import html, load_competencies, model


class ReviewTests(unittest.TestCase):
    def setUp(self):
        self.weeks = load_weeks()
        self.pilot = self.weeks["count"]
        self.data = load_competencies()

    def build(self):
        db = model(self.weeks, self.pilot, self.data)
        self.addCleanup(db.close)
        return db

    def test_pilot_mappings(self):
        guide = render_pilot(self.weeks, self.pilot)
        guide = guide.split("## Operations and tools", 1)[1]
        for step in self.pilot["activities"]:
            row = next(line for line in guide.splitlines() if line.startswith(f"| {step['id']} |"))
            for ref in activity_operations(step):
                self.assertIn(f"operations/op/{ref}.md", row)
            if "no_operation" in step:
                self.assertIn(step["no_operation"], row)
        for outcome in self.pilot["outcomes"]:
            row = next(line for line in guide.splitlines() if outcome["rationale"] in line)
            self.assertTrue(row.startswith(f"| {outcome['id']} |"))
            for ref in outcome["targets"]:
                self.assertIn(f"competencies/cmp/{ref}.md", row)
        for op, tool in self.pilot["operation_tools"].items():
            self.assertIn(f"tools/tool/{tool}.md", guide)
            self.assertIn(f"tools/tool/{tool}.md", (HELPERS.parent / f"operations/op/{op}.md").read_text())
            self.assertIn(f"operations/op/{op}.md", (HELPERS.parent / f"tools/tool/{tool}.md").read_text())

    def test_invalid_pilot_mappings(self):
        for group, field, value, error in [
            ("activities", "operations", [], "operation mapping"),
            ("activities", "no_operation", "Conflicting explanation", "operation mapping"),
            ("activities", "operations", ["OP-999"], "OP reference"),
            ("outcomes", "targets", ["CMP-999"], "CMP reference"),
            ("outcomes", "rationale", " ", "competency mapping"),
            ("operation_tools", "OP-005", "TOOL-999", "TOOL reference"),
        ]:
            with self.subTest(group=group, field=field):
                pilot = load_weeks()["count"]
                item = pilot[group] if group == "operation_tools" else pilot[group][0]
                if field == "operations":
                    item.pop("teaching", None)
                item[field] = value
                with self.assertRaisesRegex(ValueError, error):
                    render_pilot(self.weeks, pilot)

    def test_schedule_and_links(self):
        db = self.build()
        self.assertEqual(db.execute(
            "SELECT sum(minutes) FROM item WHERE week=?",
            (list(self.weeks).index("count") + 1,)).fetchone()[0], 100)
        self.assertEqual(db.execute("SELECT sum(minutes) FROM item").fetchone()[0],
                         11 * 180 - 8 * 80)
        page = html(db, self.pilot)
        ids = re.findall(r'\bid="([^"]+)"', page)
        self.assertEqual(len(ids), len(set(ids)))
        for ref in re.findall(r'href="#([^"]+)"', page):
            self.assertIn(ref, ids)
        for src, dst in db.execute("SELECT src,dst FROM link"):
            for a, b in [(src, dst), (dst, src)]:
                card = page.split(f'<article id="{a}"')[1].split("</article>")[0]
                self.assertIn(f'href="#{b}"', card)

    def test_evidence(self):
        db = self.build()
        self.assertFalse(db.execute("SELECT id FROM coverage WHERE minima").fetchall())
        self.assertEqual(set(map(tuple, db.execute("""
            SELECT src,dst,status,evidence FROM link JOIN item ON item.id=dst
            WHERE src IN ('workshop','defense') AND relation='check'"""))),
            {("workshop", "investigation", "Proposed", "Rubric"),
             ("workshop", "submission", "Proposed", "Rubric"),
             ("defense", "response", "Proposed", "Rubric")})
        self.assertEqual(dict(db.execute("""
            SELECT dst,evidence FROM link JOIN item ON item.id=dst
            WHERE src='W7-03' AND relation='check'""")),
            {"api-count": "Result", "debug-demo": "Sample", "report": "Completeness"})
        self.assertFalse(db.execute(
            "SELECT id FROM coverage WHERE NOT activities OR NOT checks").fetchall())

    def test_cycle(self):
        self.weeks["setup"]["requires"] = ["revision"]
        with self.assertRaisesRegex(ValueError, "earlier weeks"):
            self.build()

    def test_pilot_cycle(self):
        self.pilot["outcomes"][0]["requires"] = ["W7-03"]
        with self.assertRaisesRegex(ValueError, "prerequisite"):
            self.build()

    def test_unknown_reference(self):
        self.data["extra_competencies"]["W7-03"] = ["missing"]
        with self.assertRaisesRegex(ValueError, "Unknown competency"):
            self.build()

    def test_result_cannot_become_a_minimum(self):
        self.data["pilot"]["api-count"][1] = "Required minimum"
        with self.assertRaisesRegex(ValueError, "Invalid pilot evidence"):
            self.build()


if __name__ == "__main__":
    unittest.main()
