"""Check definition types at the same export boundary used by the renderers."""
import pytest

from plans import HELPERS, export_nickel


DESIGN = HELPERS.parent
FIXTURES = HELPERS / "fixtures"


def test_local_and_scheduled_lab_entities():
    source = FIXTURES / "lab-07/lab"
    local = export_nickel(source / "exercises/exercise-03/exercise.ncl")
    lab = export_nickel(source / "lab.ncl")
    assert lab["entity-type"] == "Lab"
    scheduled = lab["exercises"]["EX-03"]
    assert "id" not in local
    assert scheduled["id"] == "EX@LAB-07//EX-03"
    for exercise in (local, scheduled):
        assert exercise["entity-type"] == "Exercise"
        activity = exercise["activities"][0]
        step = activity["operations"][0]
        check = exercise["checkpoint"]["checks"][0]
        assert activity["entity-type"] == "LabActivity"
        assert step["entity-type"] == check["operations"][0]["entity-type"] == "Operation"
        assert (check["entity-type"], check["kind"]) == ("Check", "Demonstration")
        for group in (exercise["student"], exercise["checkpoint"], step["guidance"],
                      step["troubleshooting"], step["requires"]):
            assert "entity-type" not in group
        if exercise is local:
            assert activity["id"] == "predict"
            assert step["id"] == "sketch-current-rows"
            assert check["id"] == "observe"
        else:
            assert activity["id"] == "ACT@LAB-07//EX-03//predict"
            assert step["id"] == "OP@LAB-07//EX-03//ACT:predict//sketch-current-rows"
            assert check["id"] == "CHECK@LAB-07//EX-03//observe"


def test_draft_and_quiz_entities():
    draft = export_nickel(FIXTURES / "relationship-actions.ncl")["lab"]["exercises"]["EX-01"]
    assert draft["draft"] and draft["entity-type"] == "Exercise"
    assert draft["id"] == "EX@LAB-07//EX-01"
    quiz = export_nickel(FIXTURES / "operation-checks.ncl")["quiz"]
    assert quiz["entity-type"] == "Quiz"
    for question in quiz["checks"]:
        assert (question["entity-type"], question["kind"]) == ("Check", "Quiz")
        assert "entity-type" not in question["sampling"]
        assert all(op["entity-type"] == "Operation" for op in question["operations"])


def test_lecture_entities():
    lecture = export_nickel(DESIGN.parent / "lectures/lecture-01/session.ncl")
    assert lecture["entity-type"] == "Lecture"
    slide = lecture["slides"][0]
    activity = lecture["activities"][0]
    assert (slide["entity-type"], slide["id"]) == ("Slide", "predict-latest-choice")
    assert (activity["entity-type"], activity["id"]) == ("LectureActivity", "predict-latest-choice")
    assert activity["operations"][0]["entity-type"] == "Operation"
    assert lecture["problem"]["kind"] == "Problem"
    assert "entity-type" not in lecture["problem"]


@pytest.mark.parametrize("definition", [
    "local", "local.activities.predict", "local.checkpoint.checks.observe",
    "local.checkpoint.checks.observe.operations.compare", "lab", "lecture",
    "lecture.activities.predict-latest-choice", "std.array.at 0 lecture.slides",
    "fixture.exercise", "fixture.quiz", "fixture.quiz.checks.probe",
])
def test_conflicting_entity_type(tmp_path, definition):
    probe = tmp_path / "conflict.ncl"
    probe.write_text(f'''
        let lab = import "{FIXTURES}/lab-07/lab/lab.ncl" in
        let local = lab.exercises.EX-03 in
        let fixture = import "{FIXTURES}/operation-checks.ncl" in
        let lecture = import "{DESIGN.parent}/lectures/lecture-01/session.ncl" in
        (({definition}) & {{ entity-type = 'Wrong }}).entity-type
    ''')
    with pytest.raises(ValueError, match="Wrong"):
        export_nickel(probe)
