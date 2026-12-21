"""Regression tests for the one-TA workload study."""
from contextlib import redirect_stdout
from io import StringIO
import unittest

from simulate_workload import historical, load_plans, requests, schedule, simulate


class WorkloadTests(unittest.TestCase):
    def test_schedule_follows_activity_end_times(self):
        plan = next(p for p in load_plans().values() if p["id"] == "PLAN-007")
        events = schedule(plan, 5, 10)
        self.assertEqual(events, dict(support=20, first=80, last=127,
                                      peer_review_end=160, stop=170))
        plan["activities"][0]["minutes"] += 2
        plan["activities"][-1]["minutes"] -= 2
        events = schedule(plan, 5, 10)
        self.assertEqual(requests(events, {"first": {"due": [0, 2]}},
                                  {"last": {"due": [1]}})["due"], [82, 84, 130])

    def test_missing_detail(self):
        with self.assertRaisesRegex(ValueError, "timed activities"):
            schedule({"lab": {"routine": True}}, 5, 10)

    def test_tie_and_shorter_visit_before_closing(self):
        jobs = simulate({"help": [0], "due": [0], "leave": [1]}, start=0, stop=4,
                        help_minutes=5, check_minutes=3, leave_minutes=1)
        self.assertEqual([(j.kind, j.start) for j in jobs],
                         [("due", 0), ("help", None), ("leave", 3)])

    def test_historical_scenarios(self):
        output = StringIO()
        with redirect_stdout(output):
            historical()
        lines = output.getvalue().splitlines()
        for kind, counts in [("due", [7, 9, 8, 9, 8, 6, 9, 9]),
                             ("leave", [8, 8, 1, 8, 0, 1, 3, 4])]:
            self.assertEqual([int(line.split()[1].split("/")[0]) for line in lines
                              if line.startswith(f"  {kind}:")], counts)


if __name__ == "__main__":
    unittest.main()
