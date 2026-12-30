"""Keep course expectations independent of what a particular week happens to cover."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from plans import HELPERS, check_levels, export_nickel
from course_evidence import CourseEvidence
from render.progression import occurrences, preparation_gaps, weekly_outcomes
from render.progression_view import progression_view
from render.render_scope import operation_table


def review(plans, records, knowledge):
    evidence = CourseEvidence(plans)
    evidence.knowledge = knowledge
    evidence.records = records
    return "\n".join([progression_view(evidence), *preparation_gaps(evidence.scheduled, set(plans))])


class ProgressionTests(unittest.TestCase):
    def setUp(self):
        self.step = export_nickel(HELPERS / "fixtures/operation-levels.ncl")
        self.owner = "CMP:inspect-stored-state"
        self.record = export_nickel(HELPERS.parent / "competencies/cmp/inspect-stored-state.ncl")
        self.rows = self.record["indicators"]["compare-rows"]
        self.rows["expectations"].update(minimum="basic", target="intermediate")
        self.basic = self.rows["levels"]["basic"]["id"]
        self.intermediate = self.rows["levels"]["intermediate"]["id"]
        self.check, = export_nickel(HELPERS / "fixtures/check-levels.ncl")["EX-02"]["checks"]
        self.solution = self.check["operations"][0]
        self.plan = dict(id="PLAN-07", week=7, lecture=dict(activities=[self.step]), checks=[self.check])

    def report(self):
        return review({"count": self.plan}, {self.owner: self.record}, {"order": [], "by-id": {}})

    def test_multiline_operations_stay_in_one_table_row(self):
        self.step["operations"][1].update(action="Read A | B.\nCompare.", result="IDs match.\nVotes differ.")
        action = r"Read A \| B. Compare."
        self.assertIn(action, "\n".join(weekly_outcomes(self.plan)))
        self.assertIn(action + " IDs match. Votes differ.", operation_table(self.plan)[-1])

    def test_only_student_practice_generates_weekly_outcomes(self):
        self.solution["assesses"] = dict(levels=[self.intermediate])
        page = "\n".join(weekly_outcomes(self.plan))
        self.assertIn(self.rows["action"], page)
        self.assertIn("| Basic | Guided |", page)
        self.assertIn(self.step["operations"][1]["action"], page)
        self.assertNotIn("Intermediate", page)
        self.assertNotIn(self.step["operations"][0]["action"], page)
        self.assertNotIn(self.step["operations"][2]["action"], page)
        self.step["operations"][1]["practises"]["levels"].remove(self.basic)
        self.step["teaching"] = {self.owner: "guided"}
        self.assertIn("No practice mapped", "\n".join(weekly_outcomes(self.plan)))

    def test_requirements_and_prompts_cannot_supply_missing_practice(self):
        text = self.report()
        for phrase in ("Introduces · basic", "Practises · basic · guided", "Requires · intermediate",
                       "Checks · basic · guided", "No intermediate practice mapped",
                       "No independent basic check mapped", f"check-other-poll · Requires {self.intermediate}"):
            self.assertIn(phrase, text)
        self.check["guidance"] = "independent"
        self.step["operations"][1]["practises"]["levels"].append(self.intermediate)
        text = self.report()
        self.assertNotIn("No intermediate practice mapped", text)
        self.assertNotIn("No independent basic check mapped", text)
        self.assertNotIn(f"check-other-poll · Requires {self.intermediate}", text)

    def test_missing_levels_remain_unresolved(self):
        self.solution["assesses"] = dict(knowledge=dict(apply=["CONCEPT@TOPIC:database//composite-key"]))
        self.assertIn("filter-demo](../plans/plan/PLAN-07/evidence.md) · Assessment levels unknown", self.report())
        self.assertIn("unresolved", check_levels(self.check))

    def test_unsupported_check_and_pending_expectations(self):
        self.solution["assesses"] = dict(levels=[self.intermediate])
        self.rows["expectations"].update(minimum="pending", target="pending")
        text = self.report()
        self.assertIn("filter-demo//trace · Checks " + self.intermediate, text)
        self.assertNotIn("No intermediate practice mapped", text)
        self.assertNotIn("No independent basic check mapped", text)

    def test_higher_check_does_not_replace_minimum(self):
        self.solution["assesses"] = dict(levels=[self.intermediate])
        self.check["guidance"] = "independent"
        self.rows["expectations"]["target"] = "basic"
        self.step["operations"][1]["practises"] = dict(levels=[self.intermediate])
        text = self.report()
        for phrase in ("Check beyond minimum · intermediate", "No independent basic check mapped",
                       "Additional practice · intermediate", "No basic practice mapped"):
            self.assertIn(phrase, text)
        self.assertEqual(self.rows["expectations"]["minimum"], "basic")


class KnowledgeProgressionTests(unittest.TestCase):
    def setUp(self):
        fixture = export_nickel(HELPERS / "fixtures/knowledge-demands.ncl")
        self.step = fixture["activity"]
        self.op = self.step["operations"][1]
        self.reuse = self.op["practises"]["knowledge"]["apply"][0]
        self.volume = self.op["introduces"]["knowledge"][0]
        self.plan = dict(id="PLAN-03", week=3, activities=[], lecture=dict(activities=[self.step]),
                         checks=fixture["checkpoint"]["checks"])
        self.decisions = export_nickel(HELPERS / "fixtures/knowledge.ncl")

    def report(self, plans=None):
        plans = plans or {3: self.plan}
        weeks = [dict(id=p["id"], spec=dict(lecture=p.get("lecture", {}), lab={"exercises": {
            "EX-01": {"checkpoint": {"checks": p["checks"]}}}})) for p in plans.values()]
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "weeks.json").write_text(json.dumps(weeks))
            (root / "decisions.json").write_text(json.dumps(self.decisions))
            source = root / "review.ncl"
            source.write_text(f'(import "{HELPERS.parent}/curriculum/knowledge-index.ncl") '
                              '(import "decisions.json") (import "weeks.json")')
            return review(plans, {}, export_nickel(source))

    def test_only_practice_in_weekly_knowledge(self):
        weekly = "\n".join(weekly_outcomes(self.plan))
        self.assertIn("| explain, apply | Guided |", weekly)
        self.assertNotIn("recognize", weekly)
        self.assertNotIn("recall", weekly)
        self.assertNotIn("Print the rule", weekly)
        self.assertIn("Additional practice · apply", self.report())
        del self.op["practises"]["knowledge"]["explain"]
        self.assertIn("| Knowledge |", "\n".join(weekly_outcomes(self.plan)))
        del self.op["practises"]["knowledge"]
        self.assertNotIn("| Knowledge |", "\n".join(weekly_outcomes(self.plan)))
        self.assertIn("No explain practice mapped", self.report())

    def test_partial_check_and_missing_target_use(self):
        self.plan["checks"].pop()
        text = self.report()
        for phrase in ("No explain check mapped", "Check beyond expectation · apply",
                       "No recognize practice mapped", "Introduces · exposure", "Requires · recall",
                       "Week 3 · OP@LAB-03//EX-01//CHECK:predict-only//predict", "#assessment-coverage", "#operations-and-tools",
                       "Assessment levels unknown", "Order unresolved"):
            self.assertIn(phrase, text)
        self.plan["lecture"]["activities"] = []
        self.plan["checks"] = []
        self.assertIn("No explain practice mapped", self.report())

    def test_supplied_rule_does_not_match_recall(self):
        self.decisions = [dict(item=self.reuse, expectation=["recall"])]
        del self.op["practises"]["knowledge"]["explain"]
        text = self.report()
        for phrase in ("No recall practice mapped", "No recall check mapped", "Additional practice · apply",
                       "Check beyond expectation · apply", "Pending", "Requires · recall",
                       "Checks · recognize"):
            self.assertIn(phrase, text)
        self.assertEqual(self.decisions[0]["expectation"], ["recall"])
        self.decisions[0]["expectation"] = "excluded"
        self.assertIn("Excluded", self.report())
        self.assertIn("Check beyond expectation · explain", self.report())

    def test_independent_check_after_guided_practice(self):
        check = dict(self.plan["checks"][0], guidance="independent")
        self.plan["checks"] = []
        later = dict(id="PLAN-04", week=4, checks=[check])
        plans = {3: self.plan, 4: later}
        self.assertIn("Review reduced support", self.report(plans))
        del self.op["practises"]["knowledge"]
        self.step["teaching"] = {self.reuse: "guided"}
        self.assertIn("Earlier action unresolved", self.report(plans))


class PilotProgressionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from plans import load_plans

        evidence = CourseEvidence(load_plans())
        cls.page = progression_view(evidence)
        cls.rows = list(occurrences(evidence.scheduled, set()))

    def section(self, item, decision):
        section = self.page.split(item, 1)[1].split("\n### ", 1)[0]
        self.assertIn(decision, section)
        return section

    def row(self, *parts):
        matches = [line for line in self.rows if line.startswith("| ") and all(p in line for p in parts)]
        self.assertEqual(len(matches), 1, matches)
        return matches[0]

    def test_changed_volume_adds_a_prediction_to_the_proposed_explanation(self):
        item = "#replacement-reuses-mounted-data)"
        summary = self.section(item, "Proposed · explain")
        self.assertIn("No explain practice mapped", summary)
        self.assertIn("Check beyond expectation · apply", summary)
        self.assertIn("| Practises | apply | guided", self.row(item, "//save-locally-and-replace]"))
        self.assertIn("| Checks | apply | guided", self.row(item, "CHECK:mount-demo//predict]"))
        self.assertIn("| Checks | explain | guided", self.row(item, "CHECK:mount-demo//inspect-mount]"))

    def test_supplied_request_and_explanation_are_distinct(self):
        self.assertIn("| Practises | explain | guided", self.row("//explain-destinations]", "#loopback-address)"))
        item = "#loopback-only-publication)"
        self.assertIn("| Practises | explain | guided", self.row(item, "//explain-destinations]"))
        self.assertIn("| Checks | explain | guided", self.row(item, "CHECK:route-demo//explain-results]"))
        self.assertIn("| Checks | apply | guided", self.row(item, "CHECK:route-demo//diagnose]"))
        self.assertNotIn("beyond expectation", self.section(item, "Proposed"))

    def test_lookup_requirement_does_not_count_as_key_assessment(self):
        self.assertIn("| Practises | apply | independent",
                      self.row("//predict-switch-counts]", "#latest-accepted-update)"))
        key = "#composite-key)"
        self.assertIn("| Practises | explain, apply | guided", self.row("//mark-affected-row]", key))
        for operation in ("join-accounts", "group-filtered-choices"):
            self.assertFalse(any(key in line and f"//{operation}]" in line for line in self.rows))
        rule = "#latest-accepted-update)"
        self.assertIn("| Requires | apply |", self.row("//identify-latest]", rule))
        self.assertIn("| Checks | explain | guided", self.row("CHECK:filter-demo//explain-counts]", rule))
        lookup = self.row("//select-key]", key)
        self.assertIn("| Requires | apply | unknown", lookup)
        self.assertIn("| Practises | intermediate | independent · changed case |", self.row("//adapt-lookup]", "query-psql"))
        self.assertIn("No apply check mapped", self.section(key, "Proposed"))
        self.assertIn("Expectation undecided", self.section("#moving-preserves-total)", "Pending"))
