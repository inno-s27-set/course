"""Render the exported checks through student, instructor and review views."""
import pytest

from plans import HELPERS, export_nickel
from render import render_briefs, render_lab_readmes
from render.render_scope import instructor_checkpoint, teaching_rows


@pytest.fixture
def example():
    return export_nickel(HELPERS / "fixtures/operation-checks.ncl")


def test_student_prompts_and_private_method(example):
    exercise = example["exercise"]
    route, event = exercise["checkpoint"]["checks"]
    event["prompt"] += "\n\nExplain why."
    student = render_lab_readmes.render(exercise).decode()
    assert "1. Send a request from your laptop.\n   Show which event it produced." in student
    assert "2. Repeat the probe and identify the new event.\n\n   Explain why." in student
    guide = "\n".join(instructor_checkpoint(exercise))
    for field in ("ta-instructions", "hint", "limitations", "expected"):
        assert route[field] in guide and route[field] not in student
    assert "One valid method" in guide and "Accept other methods, tools and orders" in guide
    first, last = route["operations"]
    assert guide.index(first["action"]) < guide.index(last["action"])
    for op in (first, last):
        for field in ("action", "result"):
            assert op[field] in guide and op[field] not in student
    assert "recognize, explain" in guide and last["assesses"]["levels"][-1] in guide


def test_brief_shows_draft_instructions_and_preserves_quiz_needs(example):
    exercise = example["exercise"]
    ref = "EX@LAB-04//EX-03"
    exercise.update(title="Trace", implementation="draft")
    questions = [dict(q, checkpoint=ref) for q in exercise["checkpoint"]["checks"]]
    probe, paper = example["quiz"]["checks"]
    probe["software-need"] = "Capture a second trace."
    plan = dict(id="PLAN-04", title="Trace", week=4, exercises={ref: exercise},
                checks=questions)
    plan["quiz-questions"] = [probe, paper]
    brief = render_briefs.render(plan)
    assert brief.count("Send a request.") == 1
    assert all(q["id"] not in brief for q in questions)
    assert probe["software-need"] in brief and paper["no-software"] in brief
    assert "Specify software needs" not in brief
    del probe["software-need"]
    assert "Specify software needs for check CHECK@QUIZ-04//probe." in render_briefs.specification_gaps(plan)


@pytest.mark.parametrize(("kind", "label"), [
    ("ArtifactInspection", "Artifact inspection"),
    ("WrittenResponse", "Written response"),
])
def test_checkpoint_without_optional_assistance(example, kind, label):
    exercise = example["exercise"]
    check = exercise["checkpoint"]["checks"][0]
    exercise["checkpoint"]["checks"] = [check]
    check["kind"] = kind
    for field in ("hint", "ta-instructions", "limitations"):
        del check[field]
    plan = dict(checks=[check])
    guide = "\n".join(instructor_checkpoint(exercise))
    assert check["prompt"] in guide.replace("\n   ", "\n") and check["expected"] in guide
    assert label in guide and "unknown" in guide
    assert all(title not in guide for title in ("Hint on request", "TA instructions", "Limitations"))
    row, = [row for row in teaching_rows(plan) if row.column == "assessment"]
    assert row.label == f"{label} (unknown)"
