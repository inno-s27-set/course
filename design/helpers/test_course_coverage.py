import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from course_coverage import analyze, load_course


PLAN = "PLAN-01"
ITEM = "CMP-007"
EX = "LAB-01/EX-01"


def point(**kw):
    return dict(plan=PLAN, location="lab", exercise="EX-01", anchor="step", **kw)


def event(role, at, item=ITEM, **kw):
    return dict(item=item, at=at, role=role, evidence="planned", source="handout", **kw)


def edge(item):
    return dict(item=item, source="article", reason="interpret", performance="explain")


class CoverageTests(unittest.TestCase):
    def setUp(self):
        self.plan = dict(id=PLAN, week=1, exercises={EX: {}}, activities=[
            dict(id=EX + "/run", exercise=EX, operations=[dict(role="guided")] * 4)])
        self.first = point(activity="run", operation=1)
        self.second = point(activity="run", operation=2)
        self.end = point(timing="week_end")
        self.review = dict(reviews=[dict(items=[ITEM], through=self.end,
                                         evidence="planned", status="complete")])

    def run_events(self, *events):
        return analyze({PLAN: self.plan}, {PLAN: dict(self.review, events=events)}).demands

    def test_legacy_introduction_form_is_unknown(self):
        self.plan["lecture"] = dict(introduce=[ITEM])
        check = event("check", self.second, performance="explain", guidance="independent")
        demand, = self.run_events(check)
        self.assertEqual((demand.introduction, demand.preparation), ("earlier", "unknown"))
        explicit, = self.run_events(event("introduce", self.first), check)
        self.assertEqual(explicit.preparation, "sufficient")
        recognize, = self.run_events(dict(check, performance="recognize"))
        self.assertEqual(recognize.preparation, "sufficient")

    def test_entry_and_operations(self):
        self.plan["exercises"][EX]["requires"] = [ITEM]
        entry, use = self.run_events(event("demonstrate", self.first),
                                     event("assume", self.second, performance="procedure"))
        self.assertEqual((entry.introduction, entry.severity), ("late", "error"))
        self.assertEqual(use.preparation, "sufficient")
        self.review["reviews"][0]["status"] = "partial"
        entry, = self.run_events(event("introduce", self.first))
        self.assertEqual(entry.introduction, "unknown")
        self.assertEqual(len(entry.later), 1)

    def test_checks_and_unordered_links(self):
        self.plan["checks"] = [dict(id="test", checkpoint=EX + "/run", tested_tools=[ITEM]),
                               dict(id="oral", items=[ITEM])]
        for d in self.run_events(event("introduce", self.first)):
            self.assertEqual(d.introduction, "unknown")
            self.assertEqual(len(d.uncertain), 1)
        with self.assertRaisesRegex(ValueError, "operation"):
            self.run_events(event("check", dict(self.first, operation=5)))

    def test_paths_from_teaching_cycle_diamond_and_unresolved(self):
        self.review["intrinsic"] = [
            dict(item="A", requires=[edge("B"), edge("C")]),
            dict(item="B", requires=[edge("D")]),
            dict(item="C", requires=[edge("D")]),
            dict(item="D", requires=[edge("A"), edge({"unresolved": "host"})])]
        demands = self.run_events(event("introduce", self.first, "A"))
        self.assertEqual(sum(d.cycle for d in demands), 2)
        self.assertEqual(sum(d.path[-1].unresolved for d in demands), 2)
        self.assertEqual([d.path[1].item for d in demands if d.path[-1].item == "D"],
                         ["B", "C"])
        self.assertEqual(demands[0].path[-1].reason, "interpret")

    def test_scoped_entry_does_not_verify_preparation(self):
        self.review.update(entry=[dict(item=ITEM, scope="copy")],
                           diagnostics=[dict(item=ITEM, observed="one partner")])
        copy, choose = self.run_events(event("assume", self.first, scope="copy"),
                                       event("assume", self.second, scope="choose"))
        self.assertEqual((copy.introduction, copy.preparation), ("assumed on entry", "unknown"))
        self.assertEqual(choose.introduction, "missing")
        self.assertEqual(len(choose.diagnostics), 1)

    def test_later_assessment_needs_decision_practice(self):
        check = event("check", self.end, performance="changed_case", guidance="independent")
        practice = event("practise", self.second, performance="apply", guidance="guided")
        intro = event("introduce", self.first)
        _, basic, changed = self.run_events(intro, practice,
                                            dict(check, performance="apply"), check)
        self.assertEqual(basic.preparation, "sufficient")
        self.assertEqual((changed.preparation, changed.severity), ("insufficient", "error"))
        _, changed = self.run_events(intro, dict(practice, guidance="independent"), check)
        self.assertEqual(changed.preparation, "sufficient")

    def test_reading_deadline_and_evidence(self):
        self.review["readings"] = [dict(assignment="notice", passage="diagram",
            evidence="planned", completion=point(timing="before_lab"),
            teaches=[dict(item=ITEM, role="introduce")], requires=[edge("B")])]
        check = event("check", self.first)
        quiz, reading, lab, authored = self.run_events(
            check, dict(check, evidence="authored"), dict(check, at=point(timing="quiz_start")))
        self.assertEqual((lab.introduction, authored.introduction, quiz.introduction),
                         ("earlier", "unknown", "late"))
        self.assertEqual(reading.path[0].item, "B")

    def test_sibling_exercise_and_unknown_timing(self):
        other = "LAB-01/EX-02"
        self.plan["exercises"][other] = {}
        self.plan["activities"].append(dict(id=other + "/next", exercise=other))
        sibling = point(activity="next")
        sibling["exercise"] = "EX-02"
        use, = self.run_events(event("introduce", self.first), event("assume", sibling))
        self.assertEqual(use.introduction, "unknown")
        unknown, = self.run_events(event("check", point(timing="unknown")))
        self.assertEqual(unknown.introduction, "unknown")

    def test_contextual_operation_keeps_support_and_indirect_source(self):
        self.review.update(operations=[dict(at=self.second, evidence="authored",
            guidance="guided", support="copy", requires=[edge("A")])],
            intrinsic=[dict(item="A", requires=[edge("B")])])
        direct, indirect = self.run_events()
        self.assertEqual(direct.path[0].support, "copy")
        self.assertEqual(indirect.path[0], direct.path[0])
        self.assertEqual(indirect.path[1].source, "article")
        self.assertEqual(indirect.path[1].at["operation"], 2)

    def test_real_course_with_weekly_nickel_review(self):
        with TemporaryDirectory() as directory:
            Path(directory, "PLAN-01.ncl").write_text('''{
              intrinsic = [], operations = [], entry = [], diagnostics = [],
              assumptions = [], readings = [], reviews = [],
              events = [{ item = "CMP-007", role = "check", evidence = "authored",
                source = "sample", performance = "apply", guidance = "independent",
                at = {plan = "PLAN-01", location = "exam", anchor = "sample",
                      timing = "week_end"} }],
            }''')
            fixture = Path(__file__).parent / "fixtures/coverage.ncl"
            Path(directory, "PLAN-04.ncl").write_text(f'import "{fixture.resolve()}"')
            course = load_course(Path(directory))
        self.assertEqual(len(course.plans), 11)
        self.assertTrue(any(d.path[-1].unresolved for d in course.demands))
        self.assertTrue(any(d.introduction == "assumed on entry" and d.diagnostics
                            for d in course.demands))
        self.assertTrue(any(e.source == "sample" for e in course.events))
        scheduled = [e for e in course.events if e.at.get("check") == "recovery-demo"]
        self.assertTrue(any(e.item.startswith("TOOL/") for e in scheduled))
        self.assertTrue(all(e.at["_position"] for e in scheduled))
