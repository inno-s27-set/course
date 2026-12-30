import unittest

from course_coverage import analyze
from labs import index_activities
from plans import HELPERS, entry_requirements, export_nickel, load_registry, validate_operation
from render import render_coverage, render_prerequisites, render_revision
from render.render_scope import teaching_links


ROWS = "LVL@CMP:inspect-stored-state//compare-rows/"
BASIC = ROWS + "basic"
INTERMEDIATE = ROWS + "intermediate"


class OperationLevelTests(unittest.TestCase):
    def setUp(self):
        self.step = export_nickel(HELPERS / "fixtures/operation-levels.ncl")
        self.plan = dict(id="PLAN-07", week=7, lecture=dict(activities=[self.step]))
        self.plans = {7: self.plan}

    def test_worked_activity(self):
        registry = load_registry(HELPERS.parent)
        registry["items"] = set(registry["concepts"].values()) | set(registry["principles"].values())
        lab_step = self.step.copy()
        del lab_step["support"]
        index_activities("EX@LAB-07//EX-01", [lab_step], registry, {})
        self.assertEqual(entry_requirements([self.step]), [INTERMEDIATE])
        course = analyze(self.plans)
        expected = [("LVL@CMP:inspect-stored-state//select-record/basic", "introduce", "unknown"),
                    (BASIC, "practise", "guided"), (INTERMEDIATE, "assume", "independent")]

        def levels(analysis):
            return [(e.item, e.role, e.guidance) for e in analysis.events if e.item.startswith("LVL@")]

        self.assertEqual(levels(course), expected)
        need = next(d for d in course.demands if d.path[-1].item == INTERMEDIATE)
        self.assertEqual((need.earlier, need.preparation), ([], "unknown"))
        self.assertIn(INTERMEDIATE, render_coverage.render(course))
        self.assertIn("compare-rows/basic", "".join(render_revision.teaching_rows(self.plan, course.events)))
        self.assertIn("Guided practice", "".join(teaching_links(self.plan)))
        report = render_prerequisites.render(self.plans, {})
        self.assertIn(INTERMEDIATE, report)
        self.assertIn("assume (independent) | Unknown", report)

    def test_matching_level_preserves_guidance_without_proving_readiness(self):
        self.step["operations"][2]["requires"] = dict(levels=[BASIC])
        course = analyze(self.plans)
        need = next(d for d in course.demands if d.path[-1].role == "assume")
        self.assertEqual([(e.item, e.guidance) for e in need.earlier], [(BASIC, "guided")])
        self.assertEqual(need.path[-1].guidance, "independent")
        self.assertEqual(need.preparation, "unknown")
        report = render_prerequisites.render(self.plans, {})
        self.assertIn("practice (guided)", report)
        self.assertIn("assume (independent)", report)

    def test_reject_whole_competencies_and_invalid_references(self):
        op = self.step["operations"][1]
        op["practises"]["levels"].remove(BASIC)
        op["requires"] = dict(levels=["CMP:inspect-stored-state"])
        with self.assertRaisesRegex(ValueError, "Invalid levels"):
            validate_operation(op, "student", "follow-query")
        op["requires"] = {}
        for field in ("requires", "introduces", "practises"):
            with self.assertRaisesRegex(ValueError, "Invalid level reference|operation references"):
                validate_operation(dict(op, **{field: dict(levels=["LVL@CMP:inspect-stored-state//missing/basic"])}),
                                   "student", "follow-query")
        with self.assertRaisesRegex(ValueError, "conflicting"):
            validate_operation(dict(op, requires=dict(levels=[BASIC]), practises=dict(op["practises"], levels=[BASIC])), "student", "follow-query")
