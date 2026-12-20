"""Regression checks for the curriculum review."""
import re
import unittest

from render_competencies import html, load, model


class ReviewTests(unittest.TestCase):
    def setUp(self):
        self.weeks = load("scope")
        self.pilot = load("week7")
        self.data = load("competencies")

    def build(self):
        db = model(self.weeks, self.pilot, self.data)
        self.addCleanup(db.close)
        return db

    def test_schedule_and_links(self):
        db = self.build()
        self.assertEqual(db.execute(
            "SELECT sum(minutes) FROM item WHERE week=7").fetchone()[0], 100)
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
             ("defense", "response", "Proposed", "Rubric"),
             ("defense", "debugger", "Proposed", "Rubric")})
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
