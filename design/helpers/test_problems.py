"""Exercise tagged problem discovery independently of weekly scheduling."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from plans import HELPERS, export_nickel
from problems import discover, problems

CASE = '{ context = "Poll", observed = "Tie", expected = "Unanimous", stakes = "Decision" }'


class ProblemTests(unittest.TestCase):
    def test_nested_locations_and_untagged_text(self):
        case = {"kind": "Problem", "context": "Poll"}
        data = {"steps": [{"why": case}, [case]], "problem": "Prompt"}
        self.assertEqual(list(problems(data)), [
            (("steps", 0, "why"), case), (("steps", 1, 0), case)])

    def test_contract_defaults_and_rejects_invalid_records(self):
        with TemporaryDirectory() as folder:
            source = Path(folder) / "case.ncl"
            contract = HELPERS.parent / "contracts.ncl"
            for case in [CASE, CASE.replace('"Tie"', '" "'), CASE.replace('context', 'other'),
                         CASE.replace('{', "{ kind = 'Other,")]:
                source.write_text(f'let c = import "{contract}" in {{ why | c.problem = {case} }}')
                if case == CASE:
                    self.assertEqual(export_nickel(source)["why"]["kind"], "Problem")
                else:
                    with self.assertRaises(ValueError):
                        export_nickel(source)

    def test_public_plan_without_private_lab(self):
        with TemporaryDirectory() as folder:
            course = Path(folder)
            plan = course / "design/plans/plan/PLAN-01/plan.ncl"
            plan.parent.mkdir(parents=True)
            plan.write_text('{ title = "Vote", problem = ' + CASE
                            + ', lab = import "../../../../labs/lab-01/lab/lab.ncl" }')
            entry, = discover(course)
            self.assertEqual(entry["locations"], [
                {"source": str(plan.relative_to(course)), "path": ("problem",)}])

    def test_unscheduled_draft_and_reused_case(self):
        with TemporaryDirectory() as folder:
            course = Path(folder)
            draft = course / "labs/lab-01/lab/exercises/exercise-02/exercise.ncl"
            draft.parent.mkdir(parents=True)
            draft.write_text('''{
              id = "EX-02", draft = true, minutes = 10,
              student = { title = "Poll", sections = [{ heading = "Try", text = "Vote" }] },
              problem = ''' + CASE + "}")
            session = course / "lectures/lecture-01/session.ncl"
            session.parent.mkdir(parents=True)
            session.write_text(f'let c = import "{HELPERS.parent}/contracts.ncl" in '
                               f'{{ examples = [{{ why | c.problem = {CASE} }}] }}')
            entry, = discover(course)
            self.assertEqual(entry["locations"], [
                {"source": str(session.relative_to(course)), "path": ("examples", 0, "why")},
                {"source": str(draft.relative_to(course)), "path": ("problem",)}])


if __name__ == "__main__":
    unittest.main()
