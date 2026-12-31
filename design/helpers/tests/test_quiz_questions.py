"""Check the private question bank against the public schedule."""
import pytest

from course_coverage import scheduled_events
from plans import HELPERS, check_targets, check_tools, export_nickel, load_plans, load_registry, prepare_check
from render.render_quizzes import QUIZZES


def test_quiz_schedule_and_sampling():
    plans = load_plans()
    assert plans["count"]["quiz"] == "QUIZ-07"
    seen = set()
    for plan in plans.values():
        questions = plan.get("quiz-questions", [])
        assert len(questions) == (5 if 2 <= plan["week"] <= 10 else 0)
        events = [e for e in scheduled_events(plan) if e.at["location"] == "quiz"]
        assert all(e.at["timing"] == "quiz-start" and not e.item.startswith(("CMP:", "TOOL@")) for e in events)
        for number, question in enumerate(questions, 1):
            assert question["kind"] == "Quiz"
            assert question["id"] == f"CHECK@{plan['quiz']}//q{number}"
            assert question["id"] not in seen
            seen.add(question["id"])
            assert check_tools(question) == ([], True)
            assert all("tools" not in op and "knowledge" not in op and bool(op["assesses"]) != bool(op.get("review-gap"))
                       for op in question["operations"])
            samples = [e for e in events if e.role == "check" and e.at["check"] == question["id"]]
            items, levels = check_targets(question)
            assert {e.item for e in samples} == set(items + (levels or []))
            for event in samples:
                assert event.guidance == question["guidance"]
                assert all(getattr(event, k) == v for k, v in question["sampling"].items())
    assert len(seen) == 45


def test_quiz_competency_metadata_and_export(tmp_path):
    probe = tmp_path / "question.ncl"
    probe.write_text(f'''
        let quiz = import "{QUIZZES}/QUIZ-02.ncl" in
        let target = quiz.checks.q4.competency in
        {{ title = target.title, competency = target }}
    ''')
    assert export_nickel(probe) == {
        "title": "Prepare a focused change for review",
        "competency": "CMP:prepare-change",
    }


@pytest.mark.parametrize("target", [
    'r.competencies.run-known-revision.id',
    'r.concepts.test-oracle',
    'r.tools.git',
    '{ key = "missing", id = "CMP:missing" }',
])
def test_invalid_quiz_competency(tmp_path, target):
    source = (QUIZZES / "QUIZ-02.ncl").read_text().replace(
        "../../../design/", f"{HELPERS.parent}/")
    original = "competency = r.competencies.run-known-revision,"
    assert original in source
    path = tmp_path / "quiz.ncl"
    path.write_text(source.replace(original, f"competency = {target},", 1))
    with pytest.raises(ValueError):
        export_nickel(path)


def test_question_order_and_scope(tmp_path):
    path = tmp_path / "quiz.ncl"
    contract = HELPERS.parent / "assessment/quiz.ncl"
    source = (QUIZZES / "QUIZ-07.ncl").read_text().replace(
        "../../../design/", f"{HELPERS.parent}/")
    path.write_text(source.replace('"q1", "q2"', '"q2", "q1"'))
    first = export_nickel(path, contract)["checks"][0]
    assert first["id"] == "CHECK@QUIZ-07//q2"
    assert first["operations"][0]["id"] == "OP@QUIZ-07//CHECK:q2//select"
    for replacement in ('"q2", "q2"', '"q1"', '"q1", "unknown"'):
        path.write_text(source.replace('"q1", "q2"', replacement))
        with pytest.raises(ValueError):
            export_nickel(path, contract)


def test_printed_evidence_and_repeated_targets():
    from course_coverage import analyze
    from render.progression import occurrences
    from render.evidence_text import describe
    from render.weekly_intent import material

    question = export_nickel(HELPERS / "fixtures/operation-checks.ncl")["quiz"]["checks"][1]
    first, last = question["operations"]
    basic = last["assesses"]["levels"][-1]
    higher = basic.removesuffix("basic") + "intermediate"
    port, = last["assesses"]["knowledge"]["recognize"]
    first["requires"] = {"levels": [basic], "knowledge": {"recall": [port]}}
    first["assesses"]["levels"] = [higher]
    last["assesses"]["levels"].append(higher)
    registry = load_registry(HELPERS.parent)
    prepare_check(question, registry)
    knowledge = last["assesses"]["knowledge"]
    assert check_targets(question) == (knowledge["recognize"] + knowledge["apply"], [higher, basic])
    assert check_tools(question) == ([], True)
    plan = {"id": "PLAN-04", "week": 4, "quiz-questions": [question]}
    course = analyze({4: plan})
    assert not any(e.item.startswith("TOOL@") for e in course.events)
    assert any(e.role == "assume" and e.item == basic for e in course.events)
    prerequisite, = [e for e in course.events if e.item == port and e.role == "assume"]
    assert prerequisite.actions == ("recall",)
    assessed, = [d.path[0] for d in course.demands if d.path[0].item == port and d.path[0].role == "check"]
    assert assessed.actions == ("recognize", "explain")
    assert [e.actions for e in assessed.occurrences] == [("recognize",), ("recognize", "explain")]
    root, = [d.path[0] for d in course.demands if d.path[0].item == higher]
    assert [e.at["operation"] for e in root.occurrences] == [first["id"], last["id"]]
    public = describe(root) + material(root, {plan["id"]: plan}) + "\n".join(occurrences(course, set()))
    for private in (question["prompt"], question["expected"], root.scope, root.support, last["action"], last["result"]):
        assert private and private not in public

    level_only = dict(first, requires=dict(levels=[basic]), assesses=dict(levels=[higher]))
    for field in ("requires", "assesses"):
        for invalid in (question["competency"], next(k for k, tools in registry["level_tools"].items() if tools)):
            with pytest.raises(ValueError, match="Unsupported quiz reference|Invalid levels"):
                prepare_check(dict(question, operations=[dict(level_only, **{field: dict(levels=[invalid])})]), registry)


@pytest.mark.parametrize("fields", [
    "requires = {}, tools.environment = [], assesses = { knowledge.recognize = [r.concepts.published-port] }",
    "requires = {}, assesses = { competencies = [r.competencies.trace-behavior] }",
    "requires = { competencies = [r.competencies.trace-behavior] }, assesses = { knowledge.recognize = [r.concepts.published-port] }",
    "requires = {}, assesses = {}",
    'requires = {}, review-gap = "Unclear.", assesses = { knowledge.recognize = [r.concepts.published-port] }',
])
def test_invalid_quiz_targets(tmp_path, fields):
    path = tmp_path / "quiz.ncl"
    fixture = (HELPERS / "fixtures/operation-checks.ncl").read_text().replace("../../", f"{HELPERS.parent}/")
    original = 'requires = {},\n          assesses = { knowledge.recognize = [r.concepts.published-port] }'
    assert original in fixture
    path.write_text(fixture.replace(original, fields))
    with pytest.raises(ValueError):
        export_nickel(path)
