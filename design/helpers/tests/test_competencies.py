"""Regression checks for the curriculum review."""
from copy import deepcopy
import re
import unittest

from course_coverage import scheduled_events
from course_evidence import CourseEvidence, export_events
from render.render_scope import HELPERS, activity_operations, render_pilot
from plans import export_nickel, load_plans, load_registry, prepare_check, operation_ref, operation_tools, wiki_path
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

    def test_course_evidence_joins(self):
        course = CourseEvidence(self.plans)
        with course.database() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM plan").fetchone()[0], 11)
            self.assertEqual(list(db.execute("PRAGMA foreign_key_check")), [])
            self.assertEqual({r[0] for r in db.execute("SELECT id FROM level")},
                             load_registry(HELPERS.parent)["levels"])
            self.assertEqual({r[0] for r in db.execute("SELECT item FROM knowledge")},
                             set(course.knowledge["order"]))
            self.assertEqual({r[0] for r in db.execute("SELECT id FROM prompt")},
                             {r[0] for r in db.execute("SELECT id FROM item WHERE kind='Check'")})
            rows = list(export_events(db))
            self.assertEqual(len(rows), len(course.preparation.events))
            for row in rows:
                if row["operation"]:
                    self.assertIsNotNone(row["operation_order"], row["operation"])
                    self.assertIn(row["actor"], ("student", "staff"))
                    self.assertTrue((HELPERS.parents[1] / row["schedule_source"]).is_file())

    def test_pilot_mappings(self):
        guide = render_pilot(self.pilot)
        guide = guide.split("## Operations and tools", 1)[1]
        for step in self.pilot["activities"]:
            row = next(line for line in guide.splitlines() if line.startswith(f"| {step['id']} |"))
            for op in activity_operations(step):
                prose = " ".join(f"{op['action']} {op['result']}".splitlines())
                self.assertIn(f"{operation_ref(step['id'], op)} · {prose}", row)
                for tool in operation_tools(op):
                    self.assertIn(wiki_path(tool), row)

    def test_mixed_levels_share_one_competency_mapping(self):
        op = next(op for op in self.pilot["activities"][1]["operations"] if op["key"] == "adapt-lookup")
        op["practises"]["levels"].append("LVL@CMP:inspect-stored-state//interpret-row/basic")
        db = self.build()
        rows = db.execute("""SELECT detail FROM progression WHERE cmp='CMP:inspect-stored-state'
                            AND stage='Practises' AND detail LIKE '%adapt-lookup%'""").fetchall()
        self.assertEqual([r[0].split(" · ")[0] for r in rows], ["query-psql/intermediate", "interpret-row/basic"])
        self.assertEqual(db.execute("""SELECT count(*) FROM mapping
                                      WHERE cmp='CMP:inspect-stored-state' AND item='count'""").fetchone()[0], 1)

    def test_invalid_pilot_mappings(self):
        for group, field, value, error in [
            ("activities", "operations", [], "operation mapping"),
            ("activities", "no_operation", "Conflicting explanation", "operation mapping"),
            ("activities", "operations", ["OP@LAB-07//EX-01//ACT:start//missing"], "Invalid operation"),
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

    def test_exam_criteria_are_separate_from_checks(self):
        db = self.build()
        for criterion in self.data["final"]:
            self.assertIsNone(db.execute("SELECT id FROM item WHERE id=?", (criterion["id"],)).fetchone())
            self.assertIn(criterion["criterion"], db.execute(
                "SELECT body FROM item WHERE id=?", (criterion["target"],)).fetchone()[0])

    def test_scheduled_lab_without_lecture_reports_missing_source(self):
        del self.plans["access"]["lecture"]
        with self.assertRaisesRegex(ValueError, "Missing lecture.*access"):
            self.build()

    def test_exam_reference_must_link_to_design_markdown(self):
        guide = self.plans["defense"]
        for path in ("../README.md", "plans/plan.ncl", "delivery/missing.md"):
            guide["exam-reference"] = path
            with self.subTest(path=path), self.assertRaisesRegex(ValueError, "Invalid exam reference"):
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
        expected = {q["id"] for p in self.plans.values() for q in p.get("quiz-questions", [])}
        expected.update(q["id"] for p in self.plans.values() for ex in p["exercises"].values()
                        for q in ex.get("checkpoint", {}).get("checks", []))
        self.assertEqual({r[0] for r in db.execute("SELECT id FROM item WHERE kind='Check'")}, expected)
        self.assertEqual(dict(db.execute("SELECT id,checks FROM coverage WHERE NOT checks")),
                         {"defense": 0})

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
            self.assertNotIn("Individual exam pilot ·", card)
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
        self.assertIn("Practises · compare-rows/basic · OP@LAB-03//EX-03//ACT:compare//restart-postgresql", lookup)
        self.assertIn("Practises · compare-rows/basic · OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace", lookup)
        self.assertIn("Independent attempt · Before hints", lookup)
        self.assertIn("select poll and voter filters", lookup)
        self.assertIn("Practises · query-psql/intermediate · OP@LAB-07//EX-02//ACT:inspect//adapt-lookup", lookup)
        self.assertIn("local server event", lookup)
        later = lookup.split("Week 8</a>")[1]
        self.assertNotIn("CHECK@QUIZ-", later)
        self.assertEqual(later.count("No mapping"), 4)

    def test_quiz_targets_come_only_from_operations(self):
        quiz = self.pilot["quiz-questions"][0]
        level = "LVL@CMP:trace-behavior//match-events/basic"
        quiz["operations"] = [dict(quiz["operations"][0], assesses=dict(levels=[level]))]
        quiz["operations"].append(dict(quiz["operations"][0], key="repeat", id="OP@QUIZ-07//CHECK:q1//repeat"))
        db = self.build()
        rows = db.execute("SELECT cmp FROM mapping WHERE item=?", (quiz["id"],))
        self.assertEqual([row[0] for row in rows], ["CMP:trace-behavior"])
        body, = db.execute("SELECT body FROM item WHERE id=?", (quiz["id"],)).fetchone()
        self.assertEqual(body.count(level), 1)
        self.data["check-targets"][quiz["id"]] = [quiz["competency"]]
        with self.assertRaisesRegex(ValueError, "Derive quiz targets"):
            self.build()

    def test_quiz_review_keeps_solutions_private(self):
        page = html(self.build(), self.pilot)
        for question in self.pilot["quiz-questions"]:
            self.assertIn(question["id"], page)
            self.assertNotIn(question["expected"], page)
            self.assertNotIn(question["prompt"], page)

    def test_operation_check_drives_review_without_manual_target(self):
        check = export_nickel(HELPERS / "fixtures/operation-checks.ncl")["exercise"]["checkpoint"]["checks"][0]
        original = self.pilot["checks"][0]
        key = original["id"]
        for op in check["operations"]:
            op["id"] = f"OP@LAB-07//EX-01//CHECK:{original['key']}//{op['key']}"
        original.update(kind="OralExplanation", operations=check["operations"])
        self.data["check-targets"].pop(key, None)
        db = self.build()
        title, body = db.execute("SELECT title,body FROM item WHERE id=?", (key,)).fetchone()
        self.assertEqual(title, "Oral explanation")
        self.assertIn("recognize, explain", body)
        self.assertIn(check["operations"][1]["assesses"]["levels"][-1], body)
        self.assertEqual([r[0] for r in db.execute("SELECT cmp FROM mapping WHERE item=?", (key,))],
                         ["CMP:trace-behavior"])
        guide = render_pilot(self.pilot)
        self.assertIn(f"Oral explanation · {key}", guide)

    def test_checks_only_claim_explicit_levels(self):
        checkpoints = export_nickel(HELPERS / "fixtures/check-levels.ncl")
        registry = load_registry(HELPERS.parent)
        for owner, checkpoint in checkpoints.items():
            check, = checkpoint["checks"]
            prepare_check(check, registry)
            ref = check["id"]
            original = next(c for c in self.pilot["checks"] if c["id"] == ref)
            original.clear()
            original.update(check, id=ref, checkpoint=f"EX@LAB-07//{owner}")
        db = self.build()
        guide = render_pilot(self.pilot).split("## Assessment coverage")[1]
        multi, = checkpoints["EX-01"]["checks"]
        guided, = checkpoints["EX-02"]["checks"]
        self.assertEqual(len(multi["operations"][0]["assesses"]["levels"]), 2)
        row = next(line for line in guide.splitlines() if "· CHECK@LAB-07//EX-01//baseline-check" in line)
        for ref in multi["operations"][0]["assesses"]["levels"]:
            self.assertIn(ref, row)
        row = next(line for line in guide.splitlines() if "· CHECK@LAB-07//EX-02//filter-demo" in line)
        card = html(db, self.pilot).split('<article id="CHECK@LAB-07//EX-02//filter-demo"')[1].split("</article>")[0]
        for text in (row, card):
            for phrase in (guided["expected"], "guided", "Supply the query", "Can assess LVL@CMP:inspect-stored-state//compare-rows/basic"):
                self.assertIn(phrase, text)
            self.assertNotIn("compare-rows/intermediate", text)
            self.assertNotIn("match-events/basic", text)
        events = [(e.item, e.role, e.guidance) for e in scheduled_events(self.pilot)
                  if e.source == "CHECK@LAB-07//EX-02//filter-demo" and e.item.startswith("LVL@")]
        self.assertEqual(events, [(guided["operations"][0]["assesses"]["levels"][0], "check", "guided")])
        details = dict(db.execute("SELECT cmp,detail FROM progression WHERE source='CHECK@LAB-07//EX-02//filter-demo'"))
        self.assertIn("Can assess compare-rows/basic", details["CMP:inspect-stored-state"])
        self.assertIn("unresolved", details["CMP:trace-behavior"])
        self.assertIn("Can assess match-events/basic", db.execute(
            "SELECT detail FROM progression WHERE source='CHECK@LAB-07//EX-01//baseline-check' AND cmp='CMP:trace-behavior'"
        ).fetchone()[0])

    def test_invalid_assessed_levels(self):
        check = self.pilot["checks"][0]
        level = "LVL@CMP:inspect-stored-state//compare-rows/basic"
        for refs in ([level, level], [], [level.replace("compare-rows", "missing")]):
            check["operations"][0]["assesses"] = dict(levels=refs)
            with self.assertRaisesRegex(ValueError, "operation references|Invalid levels"):
                self.build()

    def test_unknown_support_and_invalid_review(self):
        del self.data["progression"]["setup"]
        demo = next(c for c in self.pilot["checks"] if c["id"] == "CHECK@LAB-07//EX-02//filter-demo")
        demo["guidance"] = "unknown"
        db = self.build()
        self.assertEqual(db.execute("""
            SELECT stage FROM progression WHERE plan='setup' AND cmp='CMP:prepare-change'
        """).fetchone()[0], "Unknown support")
        self.assertIn("Agreed · unknown", db.execute("""
            SELECT detail FROM progression WHERE source='CHECK@LAB-07//EX-02//filter-demo'
        """).fetchone()[0])
        self.data["progression"]["count"][0][1] = ["CMP:prevent-credential-disclosure"]
        with self.assertRaisesRegex(ValueError, "Invalid progression decision"):
            self.build()

    def test_cmp_check_classifications(self):
        db = self.build()
        evidence = dict(db.execute("SELECT id,evidence FROM item WHERE kind='Check'"))
        for key in ("CHECK@LAB-03//EX-02//recovery-demo", "CHECK@LAB-03//EX-04//mount-demo", "CHECK@LAB-04//EX-01//build-demo", "CHECK@LAB-04//EX-03//route-demo",
                    "CHECK@LAB-07//EX-03//replay-demo"):
            self.assertEqual(evidence[key], "Sample")
        self.assertEqual(evidence["CHECK@LAB-07//EX-04//claim"], "Practice")
        self.assertEqual(sum(kind == "Quiz" for kind in evidence.values()), 45)

    def test_invalid_cmp_references(self):
        for item, key in ((self.data["targets"]["setup"], "practice"),
                          (self.data["check-targets"], "CHECK@LAB-07//EX-02//filter-demo")):
            original = item[key]
            item[key] = ["CMP:missing"]
            with self.assertRaisesRegex(ValueError, "Invalid CMP reference"):
                self.build()
            item[key] = original
        self.data["check-targets"]["stale"] = ["CMP:trace-behavior"]
        with self.assertRaisesRegex(ValueError, "Map every check"):
            self.build()

    def test_cycle(self):
        self.plans["setup"]["requires"] = ["revision"]
        with self.assertRaisesRegex(ValueError, "earlier plans"):
            self.build()

    def test_sample_cannot_become_a_minimum(self):
        self.data["pilot"]["CHECK@LAB-07//EX-02//filter-demo"][1] = "Required minimum"
        with self.assertRaisesRegex(ValueError, "Invalid pilot evidence"):
            self.build()


if __name__ == "__main__":
    unittest.main()
