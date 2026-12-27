import unittest
from collections import Counter
from contextlib import redirect_stderr
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from render import render_coverage
from render import render_revision
from course_coverage import Event, analyze, load_course, scheduled_events
from plans import HELPERS, export_nickel, load_plans, operation_slug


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

        self.plan["coverage"] = self.review
        self.intrinsic = []

    def run_events(self, *events):
        def source(plan):
            yield from scheduled_events(plan)
            for row in events:
                yield Event(**row)

        return analyze({PLAN: self.plan}, self.intrinsic, event_source=source).demands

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
        self.intrinsic = [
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
        self.review.update(entry=[dict(item=ITEM, scope_id="copy", scope="Supplied command")],
                           diagnostics=[dict(item=ITEM, scope_id="copy", observed="one partner")])
        copy, choose = self.run_events(event("assume", self.first, scope_id="copy", scope="Repeat"),
                                       event("assume", self.second, scope_id="choose", scope="Supplied command"))
        self.assertEqual((copy.introduction, copy.preparation), ("assumed on entry", "unknown"))
        self.assertEqual(choose.introduction, "missing")
        self.assertEqual(len(copy.diagnostics), 1)
        self.assertFalse(choose.diagnostics)

    def test_preparation_matches_decision_id_even_when_wording_changes(self):
        demo = event("demonstrate", self.first, scope="Original", scope_id="copy")
        use = event("assume", self.second, scope="Rephrased", scope_id="copy", performance="procedure")
        self.assertEqual(self.run_events(demo, use)[0].preparation, "sufficient")
        for key in ("select", ""):
            other = dict(use, scope="Original", scope_id=key)
            self.assertNotEqual(self.run_events(demo, other)[0].preparation, "sufficient")

    def test_cross_week_indirect_demand_preserves_unknown_evidence(self):
        second = dict(id="PLAN-02", week=2)
        use = event("check", dict(plan="PLAN-02", location="exam", timing="week-end", anchor="Final"), "A")
        edges = [dict(item="A", requires=[edge(ITEM), edge({"unresolved": ITEM})])]

        def source(plan):
            yield Event(**(use if plan is second else event("introduce", self.first)))

        course = analyze({1: self.plan, 2: second}, edges, event_source=source)
        direct, known, unknown = course.demands
        self.assertEqual(known.introduction, "earlier")
        self.assertEqual(known.path[-1].week, 2)
        self.assertEqual(unknown.introduction, "unknown")
        self.assertFalse(unknown.earlier)
        self.assertEqual(direct.preparation, "unknown")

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
        deadline = point(timing="before-lab")
        check = event("check", self.first)
        quiz, reading, lab, authored = self.run_events(
            event("introduce", deadline), event("assume", deadline, "B"),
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
        demand = dict(edge("A"), at=self.second, role="assume", evidence="authored",
                      guidance="guided", support="copy")
        self.intrinsic = [dict(item="A", requires=[edge("B")])]
        direct, indirect = self.run_events(demand)
        self.assertEqual(direct.path[0].support, "copy")
        self.assertEqual(indirect.path[0], direct.path[0])
        self.assertEqual(indirect.path[1].source, "article")
        self.assertEqual(indirect.path[1].at["operation"], "op-two")

    def test_curl_requirements_depend_on_the_operation(self):
        curl = dict(edge("curl"), performance="procedure")
        port = dict(edge("published-port"), performance="changed-case",
                    reason="Choose the destination port")
        demands = self.run_events(
            dict(curl, at=self.first, role="assume", guidance="guided"),
            dict(curl, at=self.second, role="assume", guidance="independent", performance="apply"),
            dict(port, at=self.second, role="assume", guidance="independent"))
        self.assertEqual(
            [(d.path[0].at["operation"], d.path[0].item, d.path[0].performance)
             for d in demands],
            [("op-one", "curl", "procedure"), ("op-two", "curl", "apply"), ("op-two", "published-port", "changed-case")])

    def test_report_checks_are_read_only_and_findings_are_advisory(self):
        check = event("check", self.first, performance="apply", guidance="independent")
        self.plan.update(title="Requests", key="requests")
        self.review["reviews"][0].update(scope="Requests", limits="Lab only", source="Handout")
        course = analyze({PLAN: self.plan}, event_source=lambda plan: [Event(**check)])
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

    def test_shared_and_course_edges_keep_their_sources(self):
        graph = export_nickel(HELPERS.parent / "curriculum/prerequisites.ncl")["intrinsic"]
        shared = [row for row in graph if row["item"].startswith("PRIN@")]
        course = [row for row in graph if row["item"].startswith("CMP:")]
        self.assertEqual((len(shared), len(course)), (4, 7))
        for rows, prefix, count in ((shared, "wiki/", 5), (course, "design/competencies/", 7)):
            edges = [edge for row in rows for edge in row["requires"]]
            self.assertEqual(len(edges), count)
            self.assertTrue(all(e["reason"] and e["source"].startswith(prefix) for e in edges))

    def test_one_operation_updates_both_reports_once(self):
        annotation = dict(item=ITEM, role="practise", evidence="planned", refines=True,
                          scope="Compare the original checkout")
        operation = self.plan["activities"][0]["operations"][0]
        operation.update(practises=[ITEM], **{"teaching-evidence": [annotation]})
        self.plan.update(title="Revisions", key="revisions")
        del self.plan["coverage"]
        with patch("course_coverage.load_plans", return_value={PLAN: self.plan}):
            for prompt in ("Compare the original checkout", "Compare the updated checkout"):
                annotation["scope"] = prompt
                course = load_course()
                self.assertEqual(len(course.events), 1)
                self.assertEqual(len(course.demands), 1)
                self.assertEqual(render_revision.render(course).count(prompt), 1)
                instructor = render_coverage.render(course)
                self.assertEqual(instructor.count(prompt), 1)
                self.assertIn("No weekly review.", instructor)
                self.assertEqual(course.demands[0].introduction, "unknown")

    def test_course_judgments_dependencies_and_privacy(self):
        course = load_course()
        self.assertEqual(Counter(e.evidence for e in course.events), {"planned": 443, "authored": 151})
        self.assertEqual(len(course.reviews), 11)
        self.assertEqual(sum(len(r["assumptions"]) for r in course.reviews.values()), 19)
        limits = [b for r in course.reviews.values() for b in r["reviews"]]
        self.assertEqual(len(limits), 169)
        self.assertEqual(sum(len(b["items"]) for b in limits), 648)
        self.assertTrue(all(not b["items"] for b in limits if b["status"] == "complete"))
        self.assertTrue(any(d.path[-1].unresolved for d in course.demands))
        self.assertTrue(any(len(d.path) > 1 and d.path[-1].source.startswith("wiki/")
                            for d in course.demands))
        private = course.reviews[PLAN]
        private["diagnostics"].append(dict(item=ITEM, scope_id="copy", scope="Pilot",
                                           source="Observer", observed="PRIVATE OBSERVATION"))
        private["entry"].append(dict(item=ITEM, scope_id="copy", scope="Command",
                                     source="Rubric", justification="PRIVATE JUSTIFICATION"))
        private["reviews"][0]["limits"] = "PRIVATE LIMIT"
        private["assumptions"][0]["scope"] = "PRIVATE CLAIM"
        instructor = render_coverage.render(course)
        student = render_revision.render(course)
        for text in ("PRIVATE LIMIT", "PRIVATE CLAIM", "PRIVATE OBSERVATION", "PRIVATE JUSTIFICATION"):
            self.assertIn(text, instructor)
            self.assertNotIn(text, student)

    def test_real_course_with_nickel_fixture(self):
        plans = load_plans()
        fixture = export_nickel(HELPERS / "fixtures/coverage.ncl")
        plan = next(p for p in plans.values() if p["id"] == "PLAN-04")
        plan["coverage"] = {k: fixture[k] for k in ("entry", "diagnostics", "assumptions", "reviews")}
        op = next(op for step in plan["activities"] for op in step.get("operations", [])
                  if operation_slug(op) == "check-viewer-binding")
        op.setdefault("teaching-evidence", []).extend(fixture["teaching-evidence"])
        course = analyze(plans, fixture["intrinsic"])
        self.assertEqual(len(course.plans), 11)
        self.assertTrue(any(d.path[-1].unresolved for d in course.demands))
        self.assertTrue(any(d.introduction == "assumed on entry" and d.diagnostics
                            for d in course.demands))
        scheduled = [e for e in course.events if e.at.get("check") == "CHECK@LAB-03//EX-02//recovery-demo"]
        self.assertTrue(any(e.item.startswith("TOOL@") for e in scheduled))
        self.assertTrue(all(e.at["_position"] for e in scheduled))


if __name__ == "__main__":
    unittest.main()
