"""Regression checks for the tool exposure review."""
from collections import Counter
from copy import deepcopy
import re
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from plans import PLANS, heading_anchor, load_plans, wiki_path
from render.render_competencies import load_competencies
from render.render_tools import VIEW, coverage, generate, Use, inventory, render, reports, source_lines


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
                            and u.level.endswith("query-psql/basic") for u in practice))
        self.assertTrue(any("adapt-lookup" in u.operation and "independent" in u.detail
                            and u.level.endswith("query-psql/intermediate") for u in practice))
        self.assertFalse(any(u.category == "Individual practical" for u in uses))
        saved, = [u for u in uses if u.operation.endswith("//compare-choices")]
        self.assertEqual((saved.category, saved.tool), ("Evidence", None))
        self.assertIn("assesses LVL@CMP:inspect-stored-state//compare-rows/basic · tool-free", saved.detail)
        self.assertFalse(any(u.category == "Quiz" for u in uses))
        self.assertEqual({u.tool for u in uses if u.category == "Demonstrated"},
                         {"TOOL@TOPIC:database//pgadmin"})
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
        uses, _ = coverage(plan, profiles, self.tools)
        self.assertFalse(any(u.category == "Individual practical" for u in uses))
        self.assertEqual([u.operation for u in uses if u.category == "Evidence"], ["first", "second"])

    def test_independent_categories(self):
        self.pilot["lecture"] = {"mentioned-tools": ["TOOL@TOPIC:database//psql"], "demonstrated-tools": []}
        self.assertNotIn("tools", self.quiz["operations"][0])
        uses, unknown = self.collect()
        self.assertFalse(unknown)
        self.assertIn(Use("Mentioned", "TOOL@TOPIC:database//psql", "lecture"), uses)
        self.assertFalse(any(u.category == "Demonstrated" for u in uses))
        self.assertFalse(any(u.category == "Quiz" for u in uses))
        self.quiz["operations"][0]["assesses"] = dict(levels=["CMP:trace-behavior"])
        with self.assertRaises(ValueError):
            self.collect()

    def week(self, number, roles=(), kind=None):
        key = f"week{number}"
        plan = {"week": number, "key": key, "id": f"PLAN-{number:02}",
                "lecture": {"mentioned-tools": [], "demonstrated-tools": []},
                "activities": [], "checks": []}
        level = "LVL@CMP:inspect-stored-state//query-pgadmin/basic"
        for i, role in enumerate(roles):
            staff = role == "introduce"
            targets = dict(introduces=dict(levels=[level])) if staff else dict(practises={} if role == "assume" else dict(levels=[level]))
            op = dict(id="query", action="Query.", result="One row.", role=role,
                      requires=dict(levels=[level]) if role == "assume" else {}, **targets)
            plan["activities"].append(dict(id=f"step{i}", exercise=f"EX@LAB-{number:02}//EX-{i+1:02}",
                                           actor="staff" if staff else "student", operations=[op]))
        operations = [dict(id="verify", requires={}, assesses=dict(levels=[level]))]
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

    def test_tool_free_and_missing_checks(self):
        plan = self.week(1, ["guided"], "Sample")
        check, = plan["checks"]
        check["operations"][0]["assesses"] = dict(levels=["LVL@CMP:inspect-stored-state//compare-rows/basic"])
        uses, unknown = coverage(plan, self.data["checks"]["week1"], self.tools)
        self.assertFalse(unknown)
        self.assertIn("tool-free", uses[-1].detail)
        check["operations"] = []
        self.assertIn("Individual practical", coverage(plan, self.data["checks"]["week1"], self.tools)[1])

    def test_same_client_at_another_level_does_not_prepare_a_check(self):
        plan = self.week(1, ["guided"], "Sample")
        op = plan["checks"][0]["operations"][0]
        higher = op["assesses"]["levels"][0].replace("/basic", "/intermediate")
        op["assesses"] = dict(levels=[higher])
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
        ops.append(dict(ops[0], role="assume", requires=ops[0]["practises"], practises={}))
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
        first["quiz-questions"][0]["operations"] = []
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
        self.assertIn("[W7 · CHECK@LAB-07//EX-02//filter-demo](../plans/plan/PLAN-07/evidence.md#assessment-coverage)", result)
        session = "lectures/lecture-07/session.ncl"
        lines = (PLANS.parents[1] / session).read_text().splitlines()
        lookup = next(i for i, line in enumerate(lines, 1) if line.strip() == "lookup = {")
        self.assertIn(f"[W7 · lookup](../../{session}#L{lookup})", result)
        self.assertNotIn("ACT:recover//submit-save", result)
        self.assertRegex(result, r"W7 · ACT@LAB-07//EX-02//join\]\(../plans/plan/PLAN-07/evidence.md#operations-and-tools\) — Practised · OP@LAB-07//EX-02//ACT:join//join-accounts · Join the choices .* · guided")

    def test_invalid_references(self):
        for tools in (["TOOL@TOPIC:database//unknown"], ["TOOL@TOPIC:browser//browser", "TOOL@TOPIC:browser//browser"], ["OP@LAB-07//EX-02//ACT:join//missing"]):
            with self.subTest(tools=tools), self.assertRaises(ValueError):
                pilot = deepcopy(self.pilot)
                pilot["activities"][0]["operations"][0]["tools"] = tools
                coverage(pilot, self.profiles, self.tools)
        self.quiz["operations"][0]["tools"] = dict(environment=["TOOL@TOPIC:database//unknown"])
        with self.assertRaises(ValueError):
            self.collect()

    def test_weekly_view_reconciles_each_occurrence_and_summary(self):
        plans = load_plans()
        matrix, page = reports(plans, self.data, PLANS)

        def rows(text):
            return [[cell.strip() for cell in line.split("|")[2:-1]]
                    for line in text.splitlines() if re.match(r"^\| \[\d+\]", line)]

        expected = [[*row[:3], row[5], row[8]] for row in rows(matrix)]
        self.assertEqual(len(expected), 11)
        self.assertEqual(rows(page), expected)
        self.assertEqual(expected[6], ["?", "pgAdmin, psql", "?", "psql", "—"])

        def occurrences(text):
            return Counter(line[line.index("[W"):] for line in text.splitlines()
                           if line.startswith("- ") and "](.." in line and "[W" in line)

        self.assertEqual(occurrences(page), occurrences(matrix))
        self.assertIn("[Week 1](#week-1) · 5 · Docker", page)
        self.assertIn("[pgAdmin](#week-7)", page)
        self.assertNotIn("[psql](#week-7)", page)
        self.assertIn("//docker-version · Only if Docker is installed", page)
        self.assertRegex(page, r"\*\*pgAdmin\*\* .*Demonstrated .*staff · introduces .*query-pgadmin/basic")
        self.assertRegex(page, r"\*\*psql\*\* .*Practised .*independent · student .*query-psql/intermediate")
        self.assertRegex(page, r"//compare-choices .*assesses .*compare-rows/basic · tool-free")
        self.assertIn("Quiz target mapping needs review.", page)
        for plan in plans.values():
            for quiz in plan.get("quiz-questions", []):
                self.assertNotIn(quiz["id"], page)
        for link in set(re.findall(r"\]\(([^)]+)\)", page)):
            path, _, anchor = link.partition("#")
            target = VIEW.parent / path
            if path:
                self.assertTrue(target.is_file(), link)
            if anchor:
                lines = (target.read_text() if path else page).splitlines()
                if anchor.startswith("L"):
                    self.assertTrue(1 <= int(anchor[1:]) <= len(lines), link)
                else:
                    self.assertIn(anchor, {heading_anchor(line.lstrip("# ")) for line in lines
                                           if line.startswith("#")}, link)

    def test_missing_week_leaves_new_count_open(self):
        first = self.week(1, ["guided"])
        third = self.week(3, ["guided"])
        third["lecture"]["mentioned-tools"] = ["TOOL@TOPIC:database//psql"]
        _, page = reports({"first": first, "third": third}, self.data)
        self.assertIn("[3](#week-3) | ? | psql | pgAdmin, ? | pgAdmin", page)

    def test_drift(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "tools.md"
            view = Path(directory) / "review.md"
            generate(path, False, view)
            generate(path, True, view)
            view.write_text("stale")
            with self.assertRaisesRegex(ValueError, "Stale"):
                generate(path, True, view)
            self.assertEqual(view.read_text(), "stale")
            path.write_text("obsolete")
            with self.assertRaisesRegex(ValueError, "Stale"):
                generate(path, True)
            self.assertEqual(path.read_text(), "obsolete")


if __name__ == "__main__":
    unittest.main()
