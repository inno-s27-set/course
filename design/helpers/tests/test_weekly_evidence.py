"""Check the plan traversal separately from the legacy report loader."""
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from course_coverage import mapped_events, normalize, position, weekly_events
from plans import CURRICULUM, export_nickel, load_plans, wiki_readings

ITEM = "CMP:run-known-revision"


class WeeklyEvidenceTests(unittest.TestCase):
    def setUp(self):
        self.plan = dict(id="PLAN-01", week=1)

    def test_draft_prompt_does_not_supply_order_or_independence(self):
        prompt = dict(item=ITEM, role="check", evidence="authored", anchor="Evidence check")
        self.plan["exercises"] = {"EX@LAB-01//EX-01": {"draft": True, "teaching-evidence": [prompt]}}
        event, = weekly_events(self.plan)
        self.assertIsNone(position(self.plan, event.at))
        self.assertEqual((event.evidence, event.guidance, event.performance),
                         ("authored", "unknown", "unknown"))
        self.assertEqual(event.source, "labs/lab-01/lab/exercises/exercise-01/exercise.ncl")

    def test_multiple_actions_and_streams_on_one_operation(self):
        action = dict(item=ITEM, role="practise", evidence="authored", performance="apply")
        op = dict(id="run", role="guided", practises=[ITEM],
                  **{"teaching-evidence": [action, dict(action, performance="explain")]})
        self.plan["lecture"] = dict(activities=[dict(id="start", operations=[op])])
        planned, apply, explain = weekly_events(self.plan)
        self.assertEqual((planned.guidance, planned.evidence), ("guided", "planned"))
        self.assertEqual((apply.guidance, explain.guidance), ("unknown", "unknown"))
        self.assertEqual((apply.performance, explain.performance), ("apply", "explain"))
        self.assertEqual(position(self.plan, apply.at), position(self.plan, planned.at))
        action["refines"] = True
        with self.assertRaisesRegex(ValueError, "schedule link"):
            weekly_events(self.plan)
        action.update(evidence="planned")
        self.assertEqual(len(weekly_events(self.plan)), 2)
        op["practises"] = []
        with self.assertRaisesRegex(ValueError, "schedule link"):
            weekly_events(self.plan)

    def test_nickel_rejects_forged_owner_and_invalid_stream(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "plan.ncl"
            for invalid in ('evidence = "planned", operation = "absent"', 'evidence = "observed"'):
                with self.subTest(field=invalid):
                    path.write_text(f'''{{
                      title = "Trial",
                      lecture.slides = [{{ id = "intro", teaching-evidence = [{{
                        item = "{ITEM}", role = "introduce", {invalid},
                      }}] }}],
                    }}''')
                    with self.assertRaisesRegex(ValueError, "contract"):
                        export_nickel(path, CURRICULUM.parent / "plans/plan.ncl")

    def test_reading_needs_an_assignment_and_a_known_target(self):
        ref = next(iter(wiki_readings()))
        action = dict(item=ITEM, role="introduce", evidence="planned")
        reading = dict(assignment=ref, passage="Opening paragraph", completion="before-lab")
        reading["teaching-evidence"] = [action, dict(action, role="assume", reason="Follow the checkout")]
        self.plan["reading-evidence"] = [reading]
        with self.assertRaisesRegex(ValueError, "assignment"):
            weekly_events(self.plan)
        self.plan["readings"] = [ref]
        teaching, need = weekly_events(self.plan)
        self.assertEqual(need.reason, "Follow the checkout")
        self.assertEqual(teaching.at["timing"], "before-lab")
        self.assertIn("Opening paragraph", teaching.source)
        action["item"] = "CMP:missing"
        with self.assertRaisesRegex(ValueError, "Unknown evidence item"):
            weekly_events(self.plan)

    @unittest.skipUnless((CURRICULUM.parents[1] / "assessment/quizzes/quiz").is_dir(),
                         "requires the private quiz specifications")
    def test_migration_against_all_eleven_reviews(self):
        # Temporary parity check until TASK-248 retires the weekly reviews.
        plans = load_plans()
        self.assertEqual(len(plans), 11)
        totals = Counter()
        for plan in plans.values():
            with self.subTest(plan=plan["id"]):
                review = export_nickel(CURRICULUM / "reviews" / f"{plan['id']}.ncl",
                                       CURRICULUM / "coverage.ncl")

                def key(event):
                    event = normalize(event)
                    at = event.at
                    # Quiz locators now use one consistent one-based spelling.
                    source = event.source.replace("checks[", "check ").replace("] (one-based)", "")
                    text = tuple(" ".join(s.split()) for s in (event.scope, event.support, event.reason))
                    return (event.item, event.unresolved, event.role, event.performance, event.guidance,
                            event.evidence, text, source, at["location"], at.get("timing"),
                            at.get("check") or at.get("exercise"), position(plan, at))

                old = Counter(map(key, mapped_events(review)))
                events = weekly_events(plan)
                self.assertFalse(old - Counter(map(key, events)))
                totals.update(e.evidence for e in events)
        self.assertEqual(totals, {"planned": 443, "authored": 151})
