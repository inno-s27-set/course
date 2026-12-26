import unittest
from contextlib import redirect_stderr
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from render import render_coverage
from render import render_revision
from course_coverage import analyze, load_course
from plans import HELPERS


PLAN = "PLAN-01"
ITEM = "CMP:run-known-revision"
EX = "EX@LAB-01//EX-01"


def point(**kw):
    return dict(plan=PLAN, location="lab", exercise="EX-01", anchor="step", **kw)


def event(role, at, item=ITEM, **kw):
    return dict(item=item, at=at, role=role, evidence="planned", source="handout", **kw)


def edge(item):
    return dict(item=item, source="article", reason="interpret", performance="explain")


class CoverageTests(unittest.TestCase):
    def setUp(self):
        self.plan = dict(id=PLAN, week=1, exercises={EX: {}}, activities=[
            dict(id="ACT@LAB-01//EX-01//run", exercise=EX, operations=[dict(id=f"op-{name}", role="guided") for name in ("one", "two", "three", "four")])])
        self.first = point(activity="run", operation="op-one")
        self.second = point(activity="run", operation="op-two")
        self.end = point(timing="week-end")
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
        self.plan["checks"] = [{"id": "test", "checkpoint": EX, "tested-tools": [ITEM]},
                               dict(id="oral", items=[ITEM])]
        practical, oral = self.run_events(event("introduce", point(activity="run", operation="op-four")))
        self.assertEqual(practical.introduction, "earlier")
        self.assertEqual(oral.introduction, "unknown")
        self.assertEqual(len(oral.uncertain), 1)
        whole, _ = self.run_events(event("introduce", point(activity="run")))
        self.assertEqual(whole.introduction, "earlier")
        with self.assertRaisesRegex(ValueError, "Conflicting checkpoint"):
            self.run_events(event("check", point(activity="run", check="test")))
        with self.assertRaisesRegex(ValueError, "operation"):
            self.run_events(event("check", dict(self.first, operation="op-nine")))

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
        check = event("check", self.end, performance="changed-case", guidance="independent")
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
            evidence="planned", completion=point(timing="before-lab"),
            teaches=[dict(item=ITEM, role="introduce")], requires=[edge("B")])]
        check = event("check", self.first)
        quiz, reading, lab, authored = self.run_events(
            check, dict(check, evidence="authored"), dict(check, at=point(timing="quiz-start")))
        self.assertEqual((lab.introduction, authored.introduction, quiz.introduction),
                         ("earlier", "unknown", "late"))
        self.assertEqual(reading.path[0].item, "B")

    def test_sibling_exercise_and_unknown_timing(self):
        other = "EX@LAB-01//EX-02"
        self.plan["exercises"][other] = {}
        self.plan["activities"].append(dict(id="ACT@LAB-01//EX-02//next", exercise=other))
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
        self.assertEqual(indirect.path[1].at["operation"], "op-two")

    def test_curl_requirements_depend_on_the_operation(self):
        curl = dict(edge("curl"), performance="procedure")
        port = dict(edge("published-port"), performance="changed-case",
                    reason="Choose the destination port")
        self.review["operations"] = [
            dict(at=self.first, evidence="planned", guidance="guided",
                 support="Copy the command", requires=[curl]),
            dict(at=self.second, evidence="planned", guidance="independent",
                 support="Only the tool name", requires=[dict(curl, performance="apply"), port])]
        self.assertEqual(
            [(d.path[0].at["operation"], d.path[0].item, d.path[0].performance)
             for d in self.run_events()],
            [("op-one", "curl", "procedure"), ("op-two", "curl", "apply"), ("op-two", "published-port", "changed-case")])

    def test_report_checks_are_read_only_and_findings_are_advisory(self):
        check = event("check", self.first, performance="apply", guidance="independent")
        self.plan.update(title="Requests", key="requests")
        self.review["reviews"][0].update(scope="Requests", limits="Lab only", source="Handout")
        course = analyze({PLAN: self.plan}, {PLAN: dict(self.review, events=[check])})
        self.assertEqual(course.demands[0].severity, "error")
        for module in (render_coverage, render_revision):
            with self.subTest(report=module.OUTPUT.name), TemporaryDirectory() as directory:
                output = Path(directory, module.OUTPUT.name)
                with (
                    patch.object(module, "OUTPUT", output),
                    patch.object(module, "load_course", return_value=course),
                    patch.object(render_coverage, "course_terms", return_value=[]),
                    patch.object(module, "format_page", return_value="formatted"),
                ):
                    module.main([])
                    self.assertEqual(output.read_text(), "formatted")
                    module.main(["--check"])
                    for content in ("stale", None):
                        if content is None:
                            output.unlink()
                        else:
                            output.write_text(content)
                        errors = StringIO()
                        with redirect_stderr(errors), self.assertRaises(SystemExit) as failure:
                            module.main(["--check"])
                        self.assertNotEqual(failure.exception.code, 0)
                        self.assertIn(f"Stale {output}", errors.getvalue())
                        self.assertEqual(output.read_text() if output.exists() else None, content)

    def test_real_course_with_weekly_nickel_review(self):
        with TemporaryDirectory() as directory:
            Path(directory, "PLAN-01.ncl").write_text('''{
              intrinsic = [], operations = [], entry = [], diagnostics = [],
              assumptions = [], readings = [], reviews = [],
              events = [{ item = "CMP:run-known-revision", role = "check", evidence = "authored",
                source = "sample", performance = "apply", guidance = "independent",
                at = {plan = "PLAN-01", location = "exam", anchor = "sample",
                      timing = "week-end"} }],
            }''')
            fixture = HELPERS / "fixtures/coverage.ncl"
            Path(directory, "PLAN-04.ncl").write_text(f'import "{fixture.resolve()}"')
            course = load_course(Path(directory))
        self.assertEqual(len(course.plans), 11)
        self.assertTrue(any(d.path[-1].unresolved for d in course.demands))
        self.assertTrue(any(d.introduction == "assumed on entry" and d.diagnostics
                            for d in course.demands))
        self.assertTrue(any(e.source == "sample" for e in course.events))
        scheduled = [e for e in course.events if e.at.get("check") == "CHECK@LAB-03//EX-02//recovery-demo"]
        self.assertTrue(any(e.item.startswith("TOOL@") for e in scheduled))
        self.assertTrue(all(e.at["_position"] for e in scheduled))


if __name__ == "__main__":
    unittest.main()
