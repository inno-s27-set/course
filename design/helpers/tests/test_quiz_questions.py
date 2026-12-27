"""Check the private question bank against the public schedule."""
import pytest

from course_coverage import scheduled_events
from plans import HELPERS, export_nickel, load_plans
from render.render_quizzes import QUIZZES


def test_quiz_schedule_and_sampling():
    plans = load_plans()
    assert plans["count"]["quiz"] == "QUIZ-07"
    seen = set()
    for plan in plans.values():
        questions = plan.get("quiz-questions", [])
        assert len(questions) == (5 if 2 <= plan["week"] <= 10 else 0)
        events = [e for e in scheduled_events(plan) if e.at["location"] == "quiz"]
        assert [e.at["check"] for e in events] == [q["id"] for q in questions]
        for question, event in zip(questions, events):
            assert question["kind"] == "Quiz"
            assert question["id"].startswith(f"CHECK@{plan['quiz']}//")
            assert question["id"] not in seen
            seen.add(question["id"])
            assert event.at["timing"] == "quiz-start"
            assert event.item == question["competency"]
            assert event.guidance == question["guidance"]
            assert all(getattr(event, k) == v for k, v in question["sampling"].items())
    assert len(seen) == 45


def test_question_order_and_scope(tmp_path):
    path = tmp_path / "quiz.ncl"
    contract = HELPERS.parent / "assessment/quiz.ncl"
    source = (QUIZZES / "QUIZ-07.ncl").read_text().replace(
        "../../../design/registry.ncl", str(HELPERS.parent / "registry.ncl"))
    path.write_text(source.replace('"q1", "q2"', '"q2", "q1"'))
    first = export_nickel(path, contract)["checks"][0]
    assert first["id"] == "CHECK@QUIZ-07//q2"
    assert first["operations"][0]["id"] == "OP@QUIZ-07//CHECK:q2//select"
    for replacement in ('"q2", "q2"', '"q1"', '"q1", "unknown"'):
        path.write_text(source.replace('"q1", "q2"', replacement))
        with pytest.raises(ValueError):
            export_nickel(path, contract)
