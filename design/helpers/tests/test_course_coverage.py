import unittest
from contextlib import redirect_stderr
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from render import render_preparation
from render import render_revision
from course_coverage import Event, analyze, load_course, scheduled_events
from plans import HELPERS, export_nickel, load_plans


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
            dict(id="ACT@LAB-01//EX-01//run", exercise=EX, operations=[
                dict(id=f"op-{name}", role="guided", requires={}, practises={})
                for name in ("one", "two", "three", "four")])])
        self.first = point(activity="run", operation="op-one")
        self.second = point(activity="run", operation="op-two")
        self.end = point(timing="week-end")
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
        assumption = event("assume", point(timing="entry"))
        entry, use = self.run_events(assumption, event("demonstrate", self.first),
                                     event("assume", self.second, performance="procedure"))
        self.assertEqual((entry.introduction, entry.severity), ("unknown", "unknown"))
        self.assertEqual(use.preparation, "sufficient")
        entry, = self.run_events(assumption, event("introduce", self.first))
        self.assertEqual(entry.introduction, "unknown")
        self.assertEqual(len(entry.later), 1)

    def test_checkpoints_follow_their_exercise(self):
        level = "LVL@CMP:run-known-revision//start-and-check/basic"
        self.plan["checks"] = [dict(id="test", checkpoint=EX, operations=[dict(id="verify", requires={}, assesses=dict(levels=[level]))])]
        practical, = self.run_events(event("introduce", point(activity="run", operation="op-four"), level))
        self.assertEqual(practical.introduction, "earlier")
        whole, = self.run_events(event("introduce", point(activity="run"), level))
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

    def test_missing_materials_and_assumptions_leave_check_unknown(self):
        self.plan["inputs"] = dict(assumed=dict(background=[
            dict(item=ITEM, scope="Run a supplied command", source="Prior project")]))
        check = event("check", self.second, scope_id="copy", performance="procedure",
                      guidance="independent")
        for material in ([], [dict(event("demonstrate", self.first), evidence="authored")]):
            demand, = self.run_events(*material, check)
            self.assertEqual((demand.introduction, demand.preparation, demand.severity),
                             ("unknown", "unknown", "unknown"))

    def test_preparation_matches_decision_id_even_when_wording_changes(self):
        demo = event("demonstrate", self.first, scope="Original", scope_id="copy")
        use = event("assume", self.second, scope="Rephrased", scope_id="copy", performance="procedure")
        self.assertEqual(self.run_events(demo, use)[0].preparation, "sufficient")
        for key in ("select", ""):
            other = dict(use, scope="Original", scope_id=key)
            self.assertNotEqual(self.run_events(demo, other)[0].preparation, "sufficient")

    def test_tool_preparation_requires_the_same_level(self):
        tool = "TOOL@TOPIC:devshell//nix"
        level = "LVL@CMP:run-known-revision//activate-shell/basic"
        use = event("assume", dict(self.second, level=level), tool, performance="procedure")
        for previous, expected in [(level, "sufficient"), (level.replace("/basic", "/advanced"), "unknown"),
                                   (None, "unknown")]:
            demo = event("demonstrate", dict(self.first, level=previous), tool)
            demand, = self.run_events(demo, use)
            self.assertEqual(demand.preparation, expected)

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
        self.assertEqual((changed.preparation, changed.severity), ("unknown", "unknown"))
        _, changed = self.run_events(intro, dict(practice, guidance="independent"), check)
        self.assertEqual(changed.preparation, "sufficient")

    def test_reading_deadline_and_evidence(self):
        deadline = point(timing="before-lab")
        check = event("check", self.first)
        quiz, reading, lab, authored = self.run_events(
            event("introduce", deadline), event("assume", deadline, "B"),
            check, dict(check, evidence="authored"), dict(check, at=point(timing="quiz-start")))
        self.assertEqual((lab.introduction, authored.introduction, quiz.introduction),
                         ("earlier", "unknown", "unknown"))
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
        course = analyze({PLAN: self.plan}, event_source=lambda plan: [Event(**check)])
        self.assertEqual(course.demands[0].severity, "unknown")
        for module in (render_preparation, render_revision):
            with self.subTest(report=module.OUTPUT.name), TemporaryDirectory() as directory:
                output = Path(directory, module.OUTPUT.name)
                with (
                    patch.object(module, "OUTPUT", output),
                    patch.object(render_revision, "load_course", return_value=course),
                    patch.object(render_preparation.CourseEvidence, "load") as snapshot,
                    patch.object(module, "format_page", return_value="formatted"),
                ):
                    snapshot.return_value.preparation = course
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

    def test_one_operation_creates_one_demand(self):
        operation = self.plan["activities"][0]["operations"][0]
        operation.update(practises=dict(levels=["LVL@CMP:run-known-revision//start-and-check/basic"]))
        self.plan.update(title="Revisions", key="revisions")
        with patch("course_coverage.load_plans", return_value={PLAN: self.plan}):
            course = load_course()
            self.assertEqual(len(course.events), 1)
            self.assertEqual(len(course.demands), 1)
            instructor = render_preparation.render(course)
            self.assertIn("Preparation unknown", instructor)
            self.assertEqual(course.demands[0].introduction, "unknown")

    def test_private_assessment_material_is_excluded_from_revision(self):
        self.plan.update(title="Revisions", key="revisions")
        private = event("demonstrate", self.first, scope="PRIVATE SOLUTION")
        private["source"] = "assessment/exam.md"
        course = analyze({PLAN: self.plan}, event_source=lambda plan: [Event(**private)])
        self.assertIn("PRIVATE SOLUTION", render_preparation.render(course))
        self.assertNotIn("PRIVATE SOLUTION", render_revision.render(course))

    def test_course_dependencies_and_background_privacy(self):
        course = load_course()
        self.assertEqual({e.evidence for e in course.events}, {"planned"})
        mounts = [e for e in course.events
                  if e.at.get("level") == "LVL@CMP:recover-service//inspect-mount/basic"]
        operations = {e.at["operation"] for e in mounts}
        self.assertEqual(len(operations), 4)
        self.assertCountEqual(
            [(e.at["operation"], e.role, e.item) for e in mounts],
            [(op, "practise", "TOOL@TOPIC:containers/storage//docker") for op in operations])
        for plan in course.plans.values():
            allowed = {q["id"] for q in plan.get("quiz-questions", [])
                       if any(op["assesses"] for op in q["operations"])}
            allowed.update(q["id"] for ex in plan.get("exercises", {}).values()
                           for q in ex.get("checkpoint", {}).get("checks", []))
            actual = {e.at["check"] for e in course.events
                      if e.role == "check" and e.at["plan"] == plan["id"]}
            self.assertEqual(actual, allowed, plan["id"])
        claims = [claim for plan in course.plans.values()
                  for claim in plan["inputs"]["assumed"]["background"]]
        self.assertEqual(len(claims), 19)
        self.assertTrue(all("coverage" not in plan for plan in course.plans.values()))
        self.assertTrue(any(d.path[-1].unresolved for d in course.demands))
        self.assertTrue(any(len(d.path) > 1 and d.path[-1].source.startswith("wiki/")
                            for d in course.demands))
        claims[0].update(scope="PRIVATE CLAIM", source="PRIVATE SOURCE")
        instructor = render_preparation.render(course)
        student = render_revision.render(course)
        for text in ("PRIVATE CLAIM", "PRIVATE SOURCE"):
            self.assertIn(text, instructor)
            self.assertNotIn(text, student)

    def test_real_course_with_nickel_fixture(self):
        plans = load_plans()
        fixture = export_nickel(HELPERS / "fixtures/coverage.ncl")
        course = analyze(plans, fixture["intrinsic"])
        self.assertEqual(len(course.plans), 11)
        self.assertTrue(any(d.path[-1].source == "Networking article, loopback-only publication"
                            for d in course.demands))
        self.assertTrue(any(d.path[-1].unresolved for d in course.demands))
        scheduled = [e for e in course.events if e.at.get("check") == "CHECK@LAB-03//EX-02//recovery-demo"]
        self.assertFalse(any(e.item.startswith("TOOL@") for e in scheduled))
        self.assertCountEqual(
            [(e.at["operation"].split("//")[-1], e.item.split("//")[-1], e.role, e.guidance)
             for e in scheduled if e.item.startswith("LVL@")],
            [("retry", "retry-save/basic", "check", "guided"),
             ("compare-services", "compare-instances/basic", "check", "guided"),
             ("compare-services", "verify-recovery/basic", "check", "guided")])
        self.assertTrue(all(e.at["_position"] for e in scheduled))


if __name__ == "__main__":
    unittest.main()
