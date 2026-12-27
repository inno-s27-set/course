"""Render the exported checks through student, instructor and review views."""
import pytest

from plans import HELPERS, export_nickel
from render import render_briefs, render_lab_readmes
from render.render_scope import instructor_checkpoint, standalone_checks, teaching_rows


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
    assert "recognize, explain" in guide and last["competencies"][0] in guide


def test_brief_inherits_once_and_preserves_standalone_needs(example):
    exercise = example["exercise"]
    ref = "EX@LAB-04//EX-03"
    exercise.update(title="Trace", implementation="draft")
    questions = [dict(q, checkpoint=ref) for q in exercise["checkpoint"]["checks"]]
    probe, paper = example["standalone"]["checks"]
    probe["software-need"] = "Capture a second trace."
    plan = dict(id="PLAN-04", title="Trace", week=4, exercises={ref: exercise},
                checks=[*questions, probe, paper])
    brief = render_briefs.render(plan)
    assert brief.count("Record a request ID.") == 1
    assert all(q["id"] not in brief for q in questions)
    assert probe["software-need"] in brief and paper["no-software"] in brief
    assert "Specify software needs" not in brief
    del probe["software-need"]
    assert "Specify software needs for check probe." in render_briefs.specification_gaps(plan)


@pytest.mark.parametrize(("owner", "kind", "label"), [
    ("LAB-04", "ArtifactInspection", "Artifact inspection"),
    ("PLAN-04", "WrittenResponse", "Written response"),
    ("QUIZ-04", "Quiz", "Quiz"),
])
def test_standalone_without_optional_assistance(tmp_path, owner, kind, label):
    source = HELPERS / "fixtures/operation-checks.ncl"
    path = tmp_path / "checks.ncl"
    path.write_text(source.read_text().replace("../../", f"{HELPERS.parent}/")
                    .replace("PLAN-04", owner).replace("'Demonstration", "'" + kind))
    check = export_nickel(path)["standalone"]["checks"][0]
    for field in ("hint", "ta-instructions", "limitations"):
        del check[field]
    plan = dict(checks=[check])
    guide = "\n".join(standalone_checks(plan))
    assert check["prompt"] in guide and check["expected"] in guide
    assert label in guide and "unknown" in guide
    assert all(title not in guide for title in ("Hint on request", "TA instructions", "Limitations"))
    row, = teaching_rows(plan)
    assert row.label == f"{label} (unknown)"
