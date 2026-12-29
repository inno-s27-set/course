"""Regression checks for the tool exposure review."""
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from plans import PLANS, load_plans, operation_tools, wiki_path
from render.render_competencies import load_competencies
from render.render_tools import coverage, generate, Use, inventory, render, source_lines


def test_activity_link_ignores_matching_slide_and_operation(tmp_path):
    path = tmp_path / "session.ncl"
    path.write_text("""{
  slide-by-id = {
    trace = {},
  },
  activities-order = ["trace"],
  activities = {
    trace = {
      operations-order = ["trace"],
      operations = {
        trace = {},
      },
    },
  },
}
""")
    assert source_lines(path, ["trace"]) == {"trace": 7}


class ToolTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._pilot = load_plans()["count"]
        cls._data = load_competencies()
        cls._tools = inventory()

    def setUp(self):
        self.pilot = deepcopy(self._pilot)
        self.data = deepcopy(self._data)
        self.profiles = self.data["pilot"]
        self.tools = deepcopy(self._tools)
        self.quiz = self.pilot["quiz-questions"][0]

    def collect(self):
        return coverage(self.pilot, self.profiles, self.tools)

    def test_deployment_and_partial_draft(self):
        plan = load_plans()["persistence"]
        plan["exercises"]["EX@LAB-03//EX-05"] = {"implementation": "draft"}
        uses, unknown = coverage(plan, self.data["checks"]["persistence"], self.tools)
        self.assertTrue({"Practised", "Assumed"} <= unknown)
        practice = {u.tool for u in uses if u.category == "Practised" and u.source.startswith("ACT@LAB-03")}
        self.assertIn("TOOL@TOPIC:containers/storage//docker-compose", practice)
        self.assertNotIn("TOOL@TOPIC:database//postgresql", practice)

    def test_selected_tools_and_checks(self):
        uses, unknown = self.collect()
        self.assertFalse(unknown)
        practice = [u for u in uses if u.category == "Practised"]
        self.assertTrue(any("join-accounts" in u.operation and "guided" in u.detail
                            and u.level.endswith("compare-rows/basic") for u in practice))
        self.assertTrue(any("adapt-lookup" in u.operation and "independent" in u.detail
                            and u.level.endswith("compare-rows/intermediate") for u in practice))
        self.assertFalse(any(u.category == "Individual practical" for u in uses))
        self.assertEqual(len([u for u in uses if u.category == "Evidence"]), 4)
        self.assertFalse(any(u.category == "Quiz" for u in uses))
        self.assertEqual([u.source for u in uses if u.category == "Demonstrated"],
                         ["lecture", "lookup", "lookup", "group"])
        self.assertIn(("ACT@LAB-07//EX-01//start", "TOOL@TOPIC:integration//git"),
                      {(u.source, u.tool) for u in uses if u.category == "Mentioned"})
        self.assertEqual({u.tool for u in uses if u.category == "Practised"},
                         {"TOOL@TOPIC:database//psql"})

    def test_repeated_target_and_practice_eligibility(self):
        plan = self.week(1, ["guided"], "Sample")
        check, = plan["checks"]
        op, = check["operations"]
        check["operations"] = [dict(op, id="first"), dict(op, id="second")]
        profiles = self.data["checks"]["week1"]
        uses, _ = coverage(plan, profiles, self.tools)
        self.assertEqual([u.operation for u in uses if u.category == "Individual practical"], ["first", "second"])
        profiles[check["id"]] = ["Proposed", "Practice"]
        with self.assertRaisesRegex(ValueError, "Unexpected assessed tools"):
            coverage(plan, profiles, self.tools)

    def test_missing_selection(self):
        inspect = next(a for a in self.pilot["activities"] if a["id"] == "ACT@LAB-07//EX-02//inspect")
        capture = next(op for op in inspect["operations"]
                       if "TOOL@TOPIC:browser//browser-devtools" in operation_tools(op))
        del capture["tools"]
        uses, unknown = self.collect()
        self.assertIn("Assumed", unknown)
        self.assertEqual([u.source for u in uses if u.tool is None and u.category != "Evidence"], ["ACT@LAB-07//EX-02//inspect"])

    def test_independent_categories(self):
        self.pilot["lecture"] = {"mentioned-tools": ["TOOL@TOPIC:database//psql"], "demonstrated-tools": []}
        self.quiz["operations"][0]["tools"]["environment"] = ["TOOL@TOPIC:backend//python-debugger"]
        uses, unknown = self.collect()
        self.assertFalse(unknown)
        self.assertIn(Use("Mentioned", "TOOL@TOPIC:database//psql", "lecture"), uses)
        self.assertFalse(any(u.category == "Demonstrated" for u in uses))
        self.assertFalse(any(u.category == "Quiz" for u in uses))
        del self.quiz["operations"][0]["tools"]
        self.assertIn("Quiz", self.collect()[1])

    def week(self, number, roles=(), kind=None):
        key = f"week{number}"
        plan = {"week": number, "key": key, "id": f"PLAN-{number:02}",
                "lecture": {"mentioned-tools": [], "demonstrated-tools": []},
                "activities": [], "checks": []}
        level = "LVL@CMP:inspect-stored-state//compare-rows/basic"
        client = "TOOL@TOPIC:database//pgadmin"
        selection = dict(environment=[client], bindings=[dict(level=level, choices=[client])])
        for i, role in enumerate(roles):
            staff = role == "introduce"
            targets = dict(introduces=[level]) if staff else dict(practises=[] if role == "assume" else [level])
            op = dict(id="query", action="Query.", result="One row.", role=role,
                      requires=[level] if role == "assume" else [], tools=selection, **targets)
            plan["activities"].append(dict(id=f"step{i}", exercise=f"EX@LAB-{number:02}//EX-{i+1:02}",
                                           actor="staff" if staff else "student", operations=[op]))
        operations = [dict(id="verify", requires=[], assesses=[level], tools=selection)]
        if kind == "Quiz":
            plan["quiz-questions"] = [{"id": f"CHECK@QUIZ-{number:02}//verify", "guidance": "independent",
                                       "operations": operations}]
        elif kind:
            owner = plan["activities"][0]["exercise"]
            ref = f"CHECK@{owner[3:]}//verify"
            plan["checks"].append({"id": ref, "checkpoint": owner, "operations": operations})
            self.data["checks"][key] = {ref: ["Proposed", kind]}
        return plan

    def test_draft_exercise_keeps_known_practice_visible(self):
        plan = self.week(1, ["guided"], "Sample")
        plan["exercises"] = {"EX@LAB-01//EX-01": {"activities": plan["activities"]},
                             "EX@LAB-01//EX-02": {"draft": True}}
        uses, unknown = coverage(plan, self.data["checks"]["week1"], self.tools)
        self.assertEqual(unknown, {"Practised", "Assumed"})
        self.assertEqual([(u.category, u.tool) for u in uses],
                         [("Practised", "TOOL@TOPIC:database//pgadmin"),
                          ("Individual practical", "TOOL@TOPIC:database//pgadmin")])

    def test_environment_separates_missing_empty_and_optional_check_tools(self):
        plan = self.week(1, ["introduce", "guided"], "Sample")
        del plan["activities"][0]["operations"][0]["tools"]
        plan["activities"][1]["operations"][0]["tools"] = dict(environment=[])
        plan["checks"][0]["operations"][0]["tools"] = dict(
            environment=[], optional=["TOOL@TOPIC:database//psql"])
        result = render({"week1": plan}, self.data)
        self.assertIn("| 1 | ? | — | — | psql |", result)
        self.assertNotIn("psql (Individual practical)", result)

    def test_same_client_at_another_level_does_not_prepare_a_check(self):
        plan = self.week(1, ["guided"], "Sample")
        op = plan["checks"][0]["operations"][0]
        higher = op["assesses"][0].replace("/basic", "/intermediate")
        op["assesses"] = [higher]
        op["tools"] = deepcopy(op["tools"])
        op["tools"]["bindings"][0]["level"] = higher
        self.assertIn("pgAdmin (Individual practical). No prior practice",
                      render({"week1": plan}, self.data))

    def test_mixed_weeks(self):
        first = self.week(1, ["introduce"], "Quiz")
        first["lecture"]["mentioned-tools"] = ["TOOL@TOPIC:database//psql", "TOOL@TOPIC:database//pgadmin"]
        second = self.week(2, ["assume", "guided"], "Sample")
        second["checks"][0]["checkpoint"] = "EX@LAB-02//EX-02"
        third = self.week(3)
        del third["activities"], third["checks"]
        last = self.week(4, ["assume", "independent"], "Quiz")
        last["lecture"]["mentioned-tools"] = ["TOOL@TOPIC:browser//browser"]
        result = render({p["key"]: p for p in (last, second, first, third)}, self.data)
        self.assertIn("PLAN-01/plan.ncl) | 2 | pgAdmin, psql | — | pgAdmin, psql", result)
        self.assertIn("PLAN-02/plan.ncl) | 0 | — | pgAdmin |", result)
        self.assertIn("PLAN-04/plan.ncl) | ? | Browser | pgAdmin, ? |", result)
        self.assertNotIn("CHECK@QUIZ-01//verify", result)
        self.assertIn("pgAdmin (Assumed). No prior practice", result)
        self.assertEqual(result.count("No prior practice"), 1)
        self.assertNotIn("Prior practice unknown", result)
        self.assertIn("W2 · CHECK@LAB-02//EX-01//verify](../plans/plan/PLAN-02/plan.ncl) — Individual practical", result)
        self.assertIn("[W2](#tool-pgadmin), [W4](#tool-pgadmin) | 3 |", result)
        self.assertIn("[W1](#tool-psql) | ? | 1 |", result)
        self.assertNotIn("Staff supply", result)

    def test_practice_must_precede_assumption_within_activity(self):
        plan = self.week(1, ["guided"])
        ops = plan["activities"][0]["operations"]
        ops.append(dict(ops[0], role="assume", requires=ops[0]["practises"], practises=[]))
        self.assertNotIn("No prior practice", render({"week1": plan}, self.data))
        ops.reverse()
        self.assertIn("pgAdmin (Assumed). No prior practice", render({"week1": plan}, self.data))

    def test_checkpoint_precedes_later_practice(self):
        first = self.week(1)
        del first["activities"]
        second = self.week(2, ["introduce", "guided"], "Sample")
        second["checks"][0]["checkpoint"] = "EX@LAB-02//EX-01"
        result = render({"week1": first, "week2": second}, self.data)
        self.assertIn("pgAdmin (Individual practical). Prior practice unknown", result)
        del self.data["checks"]["week2"]
        with self.assertRaisesRegex(ValueError, "Check IDs"):
            render({"week2": second}, self.data)

    def test_unanchored_quiz_and_empty_review(self):
        first = self.week(1, ["guided"], "Quiz")
        second = self.week(2)
        result = render({"week1": first, "week2": second}, self.data)
        self.assertNotIn("pgAdmin (Quiz)", result)
        self.assertIn("PLAN-02/plan.ncl) | 0 | — | — | — | — | — | — | — | — |", result)
        del first["quiz-questions"][0]["operations"][0]["tools"]
        result = render({"week1": first}, self.data)
        self.assertIn("Tested tools unknown (Quiz)", result)
        self.assertIn("PLAN-01/plan.ncl) | 1 + ? |", result)

    def test_schedule_and_links(self):
        plans = load_plans()
        result = render(plans, self.data, PLANS)
        for plan in plans.values():
            self.assertIn(f"| [{plan['week']}](../plans/plan/{plan['id']}/plan.ncl)", result)
        for ref in self.tools:
            self.assertEqual(result.count(f"](../{wiki_path(ref)})"), 1)
        self.assertIn("[W7](#tool-pgadmin)", result)
        self.assertIn('id="tool-pgadmin"', result)
        self.assertIn("### pgAdmin", result)
        self.assertIn("[W7 · CHECK@LAB-07//EX-02//filter-demo](../plans/plan/PLAN-07/README.md#assessment-coverage)", result)
        session = "lectures/lecture-07/session.ncl"
        lines = (PLANS.parents[1] / session).read_text().splitlines()
        lookup = next(i for i, line in enumerate(lines, 1) if line.strip() == "lookup = {")
        self.assertIn(f"[W7 · lookup](../../{session}#L{lookup})", result)
        self.assertRegex(result, r"W3 · ACT@LAB-03//EX-02//recover\]\(../plans/plan/PLAN-03/README.md#operations-and-tools\) — Mentioned · OP@LAB-03//EX-02//ACT:recover//submit-save · Submit the prepared save for Bo. · guided")
        self.assertRegex(result, r"W7 · ACT@LAB-07//EX-02//join\]\(../plans/plan/PLAN-07/README.md#operations-and-tools\) — Practised · OP@LAB-07//EX-02//ACT:join//join-accounts · Join the choices .* · guided")

    def test_invalid_references(self):
        for tools in (["TOOL@TOPIC:database//unknown"], ["TOOL@TOPIC:browser//browser", "TOOL@TOPIC:browser//browser"], ["OP@LAB-07//EX-02//ACT:join//missing"]):
            with self.subTest(tools=tools), self.assertRaises(ValueError):
                pilot = deepcopy(self.pilot)
                pilot["activities"][0]["operations"][0]["tools"] = tools
                coverage(pilot, self.profiles, self.tools)
        self.quiz["operations"][0]["tools"]["environment"] = ["TOOL@TOPIC:database//unknown"]
        with self.assertRaises(ValueError):
            self.collect()

    def test_drift(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "tools.md"
            generate(path, False)
            generate(path, True)
            path.write_text("obsolete")
            with self.assertRaisesRegex(ValueError, "Stale"):
                generate(path, True)
            self.assertEqual(path.read_text(), "obsolete")


if __name__ == "__main__":
    unittest.main()
