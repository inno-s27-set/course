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

    def test_selected_tools_and_checks(self):
        uses, unknown = self.collect()
        self.assertEqual(unknown, {"Staff supply"})
        self.assertIn(Use("Practised", "TOOL@TOPIC:database//psql", "ACT@LAB-07//EX-02//join", "guided", "OP@LAB-07//EX-02//ACT:join//join-accounts · Join the choices to accounts and compare with the saved rows from before the switch."), uses)
        self.assertIn(Use("Practised", "TOOL@TOPIC:database//psql", "ACT@LAB-07//EX-02//inspect", "independent", "OP@LAB-07//EX-02//ACT:inspect//adapt-lookup · Adapt the lookup to isolate Ana’s vote before the switch."), uses)
        self.assertCountEqual([(u.tool, u.source) for u in uses if u.category == "Individual practical"],
                         [("TOOL@TOPIC:database//psql", "CHECK@LAB-07//EX-02//filter-demo"), ("TOOL@TOPIC:python//python-interpreter", "CHECK@LAB-07//EX-04//repeat-demo"),
                          ("TOOL@TOPIC:database//psql", "CHECK@LAB-07//EX-03//replay-demo"), ("TOOL@TOPIC:python//python-interpreter", "CHECK@LAB-07//EX-03//replay-demo")])
        self.assertFalse(any(u.category == "Quiz" for u in uses))
        self.assertEqual([u.source for u in uses if u.category == "Demonstrated"],
                         ["lecture", "keys", "lookup", "lookup", "lookup", "group"])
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
        assessed, = [u for u in uses if u.category == "Individual practical"]
        self.assertEqual(assessed.operation, "first, second")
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
        self.assertEqual([u.source for u in uses if u.tool is None], ["ACT@LAB-07//EX-02//inspect"])

    def test_independent_categories(self):
        self.pilot["lecture"] = {"mentioned-tools": ["TOOL@TOPIC:database//psql"], "demonstrated-tools": []}
        self.quiz["operations"][0]["tools"]["targeted"] = ["TOOL@TOPIC:backend//python-debugger"]
        uses, unknown = self.collect()
        self.assertEqual(unknown, {"Staff supply"})
        self.assertIn(Use("Mentioned", "TOOL@TOPIC:database//psql", "lecture"), uses)
        self.assertFalse(any(u.category == "Demonstrated" for u in uses))
        self.assertIn(Use("Quiz", "TOOL@TOPIC:backend//python-debugger", self.quiz["id"], "Proposed, independent"), uses)
        del self.quiz["operations"][0]["tools"]["targeted"]
        self.assertIn("Quiz", self.collect()[1])

    def week(self, number, roles=(), kind=None):
        key = f"week{number}"
        plan = {"week": number, "key": key, "id": f"PLAN-{number:02}",
                "lab": {"instructor": {"staff-tools": {}}},
                "lecture": {"mentioned-tools": [], "demonstrated-tools": []},
                "activities": [], "checks": []}
        for i, role in enumerate(roles):
            plan["lab"]["instructor"]["staff-tools"][f"step{i}"] = ["TOOL@TOPIC:browser//browser"]
            staff = role == "introduce"
            targets = dict(introduces=["CMP:inspect-stored-state"]) if staff else dict(practises=[])
            op = dict(id="query", action="Query.", result="One row.", role=role, requires=[],
                      tools=dict(targeted=["TOOL@TOPIC:database//pgadmin"]), **targets)
            plan["activities"].append(dict(id=f"step{i}", exercise=f"EX@LAB-{number:02}//EX-{i+1:02}",
                                           actor="staff" if staff else "student", operations=[op]))
        operations = [dict(id="verify", requires=[], assesses=["CMP:inspect-stored-state"],
                           tools=dict(targeted=["TOOL@TOPIC:database//pgadmin"]))]
        if kind == "Quiz":
            plan["quiz-questions"] = [{"id": f"CHECK@QUIZ-{number:02}//verify", "guidance": "independent",
                                       "operations": operations}]
        elif kind:
            owner = plan["activities"][0]["exercise"]
            ref = f"CHECK@{owner[3:]}//verify"
            plan["checks"].append({"id": ref, "checkpoint": owner, "operations": operations})
            self.data["checks"][key] = {ref: ["Proposed", kind]}
        return plan

    def test_staff_supply_is_independent_of_student_targets(self):
        plan = load_plans()["setup"]
        uses, unknown = coverage(plan, self.data["checks"]["setup"], self.tools)
        self.assertNotIn("Staff supply", unknown)
        supply = {u.tool.split("//")[-1] for u in uses if u.category == "Staff supply"}
        self.assertEqual(supply, {"github", "docker", "nix", "git", "terminal-and-shell", "python-interpreter"})
        targets = {ref.split("//")[-1] for ref in plan["outcomes"]["expected"]["tools"]}
        self.assertFalse({"github", "docker"} & targets)
        tools = plan["lab"]["instructor"]["staff-tools"]
        tools["ACT@LAB-01//EX-01//recover"] = []
        self.assertNotIn("Staff supply", coverage(plan, self.data["checks"]["setup"], self.tools)[1])
        del tools["ACT@LAB-01//EX-01//recover"]
        self.assertIn("Staff supply", coverage(plan, self.data["checks"]["setup"], self.tools)[1])

    def test_unspecified_exercise_keeps_known_staff_supply_partial(self):
        plan = self.week(1, ["guided"])
        plan["exercises"] = {"EX@LAB-01//EX-01": {}, "EX@LAB-01//EX-02": {}}
        uses, unknown = coverage(plan, {}, self.tools)
        self.assertIn("Staff supply", unknown)
        self.assertIn(Use("Staff supply", "TOOL@TOPIC:browser//browser", "step0"), uses)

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
        self.assertIn("PLAN-01/plan.ncl) | 2 | pgAdmin, psql | — | Browser", result)
        self.assertIn("PLAN-02/plan.ncl) | 0 | — | pgAdmin |", result)
        self.assertIn("PLAN-04/plan.ncl) | ? | Browser | pgAdmin, ? |", result)
        self.assertIn("W1 · CHECK@QUIZ-01//verify](../plans/plan/PLAN-01/plan.ncl) — pgAdmin (Quiz). No prior practice", result)
        self.assertIn("pgAdmin (Assumed). No prior practice", result)
        self.assertEqual(result.count("No prior practice"), 2)
        self.assertNotIn("Prior practice unknown", result)
        self.assertIn("W2 · CHECK@LAB-02//EX-01//verify](../plans/plan/PLAN-02/plan.ncl) — Individual practical", result)
        self.assertIn("[W2](#tool-pgadmin), [W4](#tool-pgadmin) | 3 |", result)
        self.assertIn("[W1](#tool-psql) | ? | 1 |", result)
        self.assertIn("W1 · step0](../labs/instructor/lab-01.ncl)", result)

    def test_practice_must_precede_assumption_within_activity(self):
        plan = self.week(1, ["guided"])
        ops = plan["activities"][0]["operations"]
        ops.append(dict(ops[0], role="assume"))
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
        self.assertIn("pgAdmin (Quiz). No prior practice", result)
        self.assertIn("PLAN-02/plan.ncl) | 0 | — | — | ? | — | — | — | — | — | — |", result)
        del first["quiz-questions"][0]["operations"][0]["tools"]["targeted"]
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
        self.assertIn("[W4 · CHECK@LAB-04//EX-01//build-demo](../plans/plan/PLAN-04/README.md#assessment-coverage)", result)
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
        self.quiz["operations"][0]["tools"]["targeted"] = ["TOOL@TOPIC:database//unknown"]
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
