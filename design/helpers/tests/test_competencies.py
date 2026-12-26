"""Regression checks for the curriculum review."""
from copy import deepcopy
import re
import unittest

from course_coverage import scheduled_events
from render.render_scope import HELPERS, activity_operations, render_pilot
from plans import export_nickel, load_plans, load_registry, prepare_check, operation_ref, wiki_path
from render.render_competencies import html, load_competencies, model


class ReviewTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._plans = load_plans()
        cls._data = load_competencies()

    def setUp(self):
        self.plans = deepcopy(self._plans)
        self.pilot = self.plans["count"]
        self.data = deepcopy(self._data)

    def build(self):
        db = model(self.plans, self.pilot, self.data)
        self.addCleanup(db.close)
        return db

    def test_pilot_mappings(self):
        guide = render_pilot(self.pilot)
        guide = guide.split("## Operations and tools", 1)[1]
        for step in self.pilot["activities"]:
            row = next(line for line in guide.splitlines() if line.startswith(f"| {step['id']} |"))
            for op in activity_operations(step):
                self.assertIn(f"{operation_ref(step['id'], op)} · {op['action']} {op['result']}", row)
                for tool in op["tools"]:
                    self.assertIn(wiki_path(tool), row)
        for outcome in self.pilot["outcomes"]:
            row = next(line for line in guide.splitlines() if outcome["rationale"] in line)
            self.assertTrue(row.startswith(f"| {outcome['id']} |"))
            for ref in outcome["targets"]:
                owner, path = ref.removeprefix("LVL@CMP:").split("//")
                self.assertIn(f"competencies/cmp/{owner}.md", row)
                self.assertIn(path, row)

    def test_mixed_levels_share_one_competency_mapping(self):
        outcome = self.pilot["outcomes"][1]
        self.assertEqual(outcome["id"], "OUT:trace-vote")
        self.assertIn("LVL@CMP:trace-behavior//match-events/basic", outcome["targets"])
        self.assertIn("LVL@CMP:inspect-stored-state//compare-rows/intermediate", outcome["targets"])
        outcome["targets"].append("LVL@CMP:inspect-stored-state//interpret-row/basic")
        db = self.build()
        owner = "CMP:inspect-stored-state"
        stage = "OUT@PLAN-07//trace-vote"
        rows = db.execute("SELECT detail FROM progression WHERE cmp=? AND stage=?", (owner, stage)).fetchall()
        self.assertEqual(len(rows), 1)
        self.assertIn("compare-rows/intermediate, interpret-row/basic", rows[0][0])
        self.assertEqual(db.execute("SELECT count(*) FROM mapping WHERE cmp=? AND item=?",
                                    (owner, stage)).fetchone()[0], 1)

    def test_invalid_pilot_mappings(self):
        for group, field, value, error in [
            ("activities", "operations", [], "operation mapping"),
            ("activities", "no_operation", "Conflicting explanation", "operation mapping"),
            ("activities", "operations", ["OP@LAB-07//EX-01//ACT:start//missing"], "Invalid operation"),
            ("outcomes", "targets", ["CMP:missing"], "level reference"),
            ("outcomes", "rationale", " ", "competency mapping"),
        ]:
            with self.subTest(group=group, field=field):
                pilot = deepcopy(self.pilot)
                item = pilot[group][0]
                item[field] = value
                with self.assertRaisesRegex(ValueError, error):
                    render_pilot(pilot)

    def test_draft_without_activities_counts_once_in_a_mixed_lab(self):
        ref = "EX@LAB-07//EX-05"
        self.pilot["exercises"][ref] = dict(title="Compare", minutes=10, implementation="draft")
        self.pilot["lab"]["tasks"].append([10, "Compare"])
        self.pilot["lab"]["minutes"] += 10
        db = self.build()
        self.assertEqual(db.execute("SELECT minutes FROM item WHERE id=?", (ref,)).fetchone()[0], 10)
        self.assertEqual(db.execute("SELECT sum(minutes) FROM item WHERE week=7").fetchone()[0], 110)
        self.assertIn("Activities have yet to be defined.", render_pilot(self.pilot))

    def test_final_check_requires_a_valid_key(self):
        for key in ("old_key", "BadKey", "bad--key", "bad-"):
            with self.subTest(key=key), self.assertRaisesRegex(ValueError, "Invalid ID"):
                self.data["final"][0]["id"] = key
                self.build()

    def test_schedule_and_links(self):
        db = self.build()
        self.assertEqual(db.execute(
            "SELECT sum(minutes) FROM item WHERE week=?",
            (list(self.plans).index("count") + 1,)).fetchone()[0], 100)
        self.assertEqual(db.execute("SELECT sum(minutes) FROM item").fetchone()[0],
                         11 * 180 - 8 * 80)
        page = html(db, self.pilot)
        buttons = re.findall(r'<button value="(\d+)">([^<]+)</button>', page)
        self.assertEqual(len(buttons), len(self.plans))
        for (week, title), plan in zip(buttons, self.plans.values()):
            self.assertEqual(int(week), plan["week"])
            self.assertTrue(title.endswith(f" · {plan['lab']['minutes']} min"), title)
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
            WHERE src='OUT@PLAN-07//distinguish-faults' AND relation='check'""")),
            {"api-count": "Result", "CHECK@LAB-07//EX-03//replay-demo": "Sample", "report": "Completeness"})
        self.assertFalse(db.execute(
            "SELECT id FROM coverage WHERE NOT activities OR NOT checks").fetchall())

    def test_cmp_review(self):
        db = self.build()
        page = html(db, self.pilot)
        records = {f"CMP:{p.stem}" for p in (HELPERS.parent / "competencies/cmp").glob("*.md")}
        self.assertEqual(set(re.findall(r'<article id="(CMP:[a-z0-9-]+)"', page)), records)
        for ref in records:
            card = page.split(f'<article id="{ref}"')[1].split("</article>")[0]
            self.assertIn(f'href="../competencies/cmp/{ref.removeprefix('CMP:')}.md"', card)
            self.assertIn("Practice ·", card)
            self.assertIn("Gap ·", card)
            if ref not in {
                "CMP:reproduce-discrepancy", "CMP:trace-behavior", "CMP:diagnose-discrepancy",
                "CMP:evaluate-repairs", "CMP:judge-compliance", "CMP:evaluate-check", "CMP:communicate-evidence",
            }:
                self.assertIn("Individual exam pilot · None mapped", card)
            else:
                self.assertIn('Individual exam pilot · <a', card)
            self.assertNotIn("Automatic results only", card)
        for ref, key in db.execute("SELECT cmp,item FROM mapping"):
            for src, dst in ((ref, key), (key, ref)):
                card = page.split(f'<article id="{src}"')[1].split("</article>")[0]
                self.assertIn(f'href="#{dst}"', card)
        self.assertIn("earlier counting pilot", page)
        self.assertIn("planned opportunities", page)

    def test_progression_in_teaching_order(self):
        page = html(self.build(), self.pilot)
        for ref in self.data["gaps"]:
            card = page.split(f'<article id="{ref}"')[1].split("</article>")[0]
            self.assertNotIn("Dependencies ·", card)
            self.assertEqual(re.findall(r'PLAN-(\d+)/README.md">Week (\d+)', card),
                             [(f"{w:02}", str(w)) for w in range(1, 12)])
        gap = page.split('<article id="CMP:prevent-credential-disclosure"')[1].split("</article>")[0]
        self.assertEqual(gap.count("No mapping"), 11)
        lookup = page.split('<article id="CMP:inspect-stored-state"')[1].split("</details>")[0]
        self.assertIn("Guided practice · Staff supply the lookup", lookup)
        self.assertIn("OUT@PLAN-03//diagnose-storage · compare-rows/basic · predict-storage, predict-source, ACT@LAB-03//EX-03//compare", lookup)
        self.assertIn("OUT@PLAN-03//repair-mount · compare-rows/basic · ACT@LAB-03//EX-04//repair", lookup)
        self.assertIn("Independent attempt · Before hints", lookup)
        self.assertIn("select poll and voter filters", lookup)
        self.assertIn("OUT@PLAN-07//trace-vote · compare-rows/intermediate · identify, history, ACT@LAB-07//EX-02//inspect, ACT@LAB-07//EX-02//join, ACT@LAB-07//EX-02//page", lookup)
        self.assertIn("local server event", lookup)
        self.assertEqual(lookup.split("Week 8</a>")[1].count("No mapping"), 4)

    def test_shared_sample_and_automatic_result(self):
        db = self.build()
        self.assertEqual(list(map(tuple, db.execute("""
            SELECT plan,stage FROM progression
            WHERE cmp='CMP:explain-transformation' AND source='debug-visit' ORDER BY plan"""))),
            [("access", "Sample"), ("handler", "Sample")])
        results = list(map(tuple, db.execute("""
            SELECT cmp,stage,detail FROM progression
            WHERE source='api-count' ORDER BY cmp""")))
        self.assertEqual(results, [(ref, "Result", "Agreed · Student method unobserved · Indicator levels unresolved")
                                   for ref in ("CMP:judge-compliance", "CMP:reconcile-metric")])

    def test_assessed_levels_and_unsampled_targets(self):
        checkpoints = export_nickel(HELPERS / "fixtures/check-levels.ncl")
        registry = load_registry(HELPERS.parent)
        for owner, checkpoint in checkpoints.items():
            check, = checkpoint["checks"]
            prepare_check(check, self.pilot["id"], registry)
            ref = f"CHECK@LAB-07//{owner}//{check['id']}"
            original = next(c for c in self.pilot["checks"] if c["id"] == ref)
            original.update(check, id=ref)
        db = self.build()
        guide = render_pilot(self.pilot).split("## Assessment coverage")[1]
        multi, = checkpoints["EX-01"]["checks"]
        guided, = checkpoints["EX-02"]["checks"]
        self.assertEqual(multi["outcomes"], ["OUT:verify-baseline", "OUT:trace-vote"])
        self.assertEqual(len(multi["assesses"]), 2)
        row = next(line for line in guide.splitlines() if "· CHECK@LAB-07//EX-01//baseline-check" in line)
        for ref in multi["outcomes"] + multi["assesses"]:
            self.assertIn(ref, row)
        self.assertNotIn("OUT:verify-baseline targets not sampled", row)
        row = next(line for line in guide.splitlines() if "· CHECK@LAB-07//EX-02//filter-demo" in line)
        card = html(db, self.pilot).split('<article id="CHECK@LAB-07//EX-02//filter-demo"')[1].split("</article>")[0]
        for text in (row, card):
            for phrase in (guided["evidence"], "guided", "Supply the query", "Can assess LVL@CMP:inspect-stored-state//compare-rows/basic",
                           "targets not sampled", "compare-rows/intermediate", "match-events/basic"):
                self.assertIn(phrase, text)
        events = [(e.item, e.role, e.guidance) for e in scheduled_events(self.pilot)
                  if e.source == "CHECK@LAB-07//EX-02//filter-demo" and e.item.startswith("LVL@")]
        self.assertEqual(events, [(guided["assesses"][0], "check", "guided")])
        details = dict(db.execute("SELECT cmp,detail FROM progression WHERE source='CHECK@LAB-07//EX-02//filter-demo'"))
        self.assertIn("Can assess compare-rows/basic", details["CMP:inspect-stored-state"])
        self.assertIn("unresolved", details["CMP:trace-behavior"])
        self.assertIn("Can assess match-events/basic", db.execute(
            "SELECT detail FROM progression WHERE source='CHECK@LAB-07//EX-01//baseline-check' AND cmp='CMP:trace-behavior'"
        ).fetchone()[0])

    def test_invalid_assessed_levels(self):
        check = self.pilot["checks"][0]
        level = "LVL@CMP:inspect-stored-state//compare-rows/basic"
        for refs in ([], [level, level], ["CMP:inspect-stored-state"], [level.replace("compare-rows", "missing")]):
            check["assesses"] = refs
            with self.assertRaisesRegex(ValueError, "assessed levels"):
                self.build()

    def test_unknown_support_and_invalid_review(self):
        del self.data["progression"]["setup"]
        demo = next(c for c in self.pilot["checks"] if c["id"] == "CHECK@LAB-07//EX-02//filter-demo")
        del demo["guidance"]
        db = self.build()
        self.assertEqual(db.execute("""
            SELECT stage FROM progression WHERE plan='setup' AND cmp='CMP:prepare-change'
        """).fetchone()[0], "Unknown support")
        self.assertIn("support unknown", db.execute("""
            SELECT detail FROM progression WHERE source='CHECK@LAB-07//EX-02//filter-demo'
        """).fetchone()[0])
        self.data["progression"]["count"][0][1] = ["CMP:prevent-credential-disclosure"]
        with self.assertRaisesRegex(ValueError, "Invalid progression decision"):
            self.build()

    def test_cmp_check_classifications(self):
        db = self.build()
        evidence = dict(db.execute("SELECT id,evidence FROM item WHERE kind='Check'"))
        for key in ("CHECK@LAB-03//EX-02//recovery-demo", "CHECK@LAB-03//EX-04//mount-demo", "CHECK@LAB-04//EX-01//build-demo", "CHECK@LAB-04//EX-03//route-demo",
                    "debug-visit", "CHECK@LAB-07//EX-03//replay-demo"):
            self.assertEqual(evidence[key], "Sample")
        self.assertEqual(evidence["api-filter"], "Result")
        self.assertEqual(evidence["api-count"], "Result")
        self.assertEqual(evidence["report"], "Completeness")
        self.assertEqual(evidence["quiz"], "Quiz")
        self.assertEqual(evidence["CHECK@LAB-07//EX-04//claim"], "Practice")
        self.assertEqual({r[0] for r in db.execute(
            "SELECT src FROM link WHERE dst='debug-visit'")}, {"access", "handler"})
        visit = db.execute("SELECT * FROM item WHERE id='debug-visit'").fetchone()
        self.assertEqual(visit["status"], "Proposed")
        for phrase in ("breakpoint", "caller", "Guided work counts only for participation",
                       "no points", "no proficiency minimum"):
            self.assertIn(phrase, visit["body"])
        for row in db.execute("SELECT * FROM item WHERE week=11 OR evidence='Rubric'"):
            self.assertNotIn("debugger", row["body"].lower())

    def test_invalid_cmp_references(self):
        for item, key in ((self.data["targets"]["setup"], "practice"),
                          (self.data["check-targets"], "api-count")):
            original = item[key]
            item[key] = ["CMP:missing"]
            with self.assertRaisesRegex(ValueError, "Invalid CMP reference"):
                self.build()
            item[key] = original
        del self.data["check-targets"]["CHECK@LAB-07//EX-03//replay-demo"]
        with self.assertRaisesRegex(ValueError, "Map every check"):
            self.build()

    def test_cycle(self):
        self.plans["setup"]["requires"] = ["revision"]
        with self.assertRaisesRegex(ValueError, "earlier plans"):
            self.build()

    def test_pilot_cycle(self):
        self.pilot["outcomes"][0]["requires"] = ["OUT:distinguish-faults"]
        with self.assertRaisesRegex(ValueError, "prerequisite"):
            self.build()

    def test_unknown_reference(self):
        self.data["extra-competencies"]["OUT@PLAN-07//distinguish-faults"] = ["missing"]
        with self.assertRaisesRegex(ValueError, "Unknown competency"):
            self.build()

    def test_result_cannot_become_a_minimum(self):
        self.data["pilot"]["api-count"][1] = "Required minimum"
        with self.assertRaisesRegex(ValueError, "Invalid pilot evidence"):
            self.build()


if __name__ == "__main__":
    unittest.main()
