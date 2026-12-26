"""Regression tests for the one-TA workload study."""
import unittest

from simulate_workload import load_plans, requests, schedule, simulate


class WorkloadTests(unittest.TestCase):
    def test_schedule_follows_activity_end_times(self):
        plan = next(p for p in load_plans().values() if p["id"] == "PLAN-07")
        events = schedule(plan, 5, 10)
        self.assertEqual(events, {"support": 20, "first": 80, "last": 127,
                                  "peer-review-end": 160, "stop": 170})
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

if __name__ == "__main__":
    unittest.main()
