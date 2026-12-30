"""Check student routes and publication limits against the real planning inputs."""
from pathlib import Path

from render.render_scope import views
from render.student_weeks import student_pages

from .support import unchanged_plans


def test_student_week_routes():
    plans = unchanged_plans()
    root = Path("design/plans")
    pages = views(plans, root)
    schedule = pages[Path("students/schedule.md")]
    guide = pages[Path("students/views/weeks.md")]
    rows = [line for line in schedule.splitlines() if line.startswith("| [Week ")]
    _, *sections = guide.split("## Week ")
    assert len(rows) == len(sections) == 11
    for plan, row, section in zip(plans.values(), rows, sections, strict=True):
        number = plan["week"]
        assert row.startswith(f"| [Week {number}](views/weeks.md#week-{number})")
        assert section.startswith(f"{number}\n")
        assert "**Self-check**" in section
        assert plan["outcomes"]["expected"]["scope"].splitlines()[0] in section
        assert f"(../revision.md#week-{number})" in section
        for key in plan["requires"]:
            assert f"(#week-{plans[key]['week']})" in section
        if "quiz" in plan:
            assert f"(revision.md#week-{number - 1})" in row
        else:
            assert row.endswith(" None |")
    assert "setup.md#before-class" in rows[0]
    assert "Quiz on Week 3" in rows[3]
    assert "Last quiz" in rows[9] and "individual investigation" in rows[9]
    assert "Live defense" in rows[10]
    for text in ("Compare restart and replacement", "wiki/containers/storage.md",
                 "practice.md#where-did-the-vote-go", "session 4", "failed read", "No public lab link"):
        assert text in sections[2]
    for private in ("labs/", "lectures/", "TA.md", "assessment/", "plan.ncl)", "QUIZ-", "CHECK@"):
        assert private not in guide + schedule


def test_student_pages_follow_updated_and_partial_plans():
    plans = unchanged_plans()
    plan = plans["persistence"]
    plan["lecture"]["question"] = "Does the vote survive a new container?"
    plan["outcomes"]["expected"]["scope"] = "Compare the two mount sources."
    plan["context"] = "PRIVATE"
    plan["checks"] = [{"prompt": "PRIVATE"}]
    plan["quiz-questions"] = [{"prompt": "PRIVATE"}]
    plans["staging"] = {"week": 4, "key": "staging", "requires": ["persistence"]}
    schedule, guide = student_pages(plans, Path("students"), "generated").values()
    assert "PRIVATE" not in schedule + guide
    assert plan["lecture"]["question"] in schedule and plan["lecture"]["question"] in guide
    row = next(line for line in schedule.splitlines() if line.startswith("| [Week 4]"))
    assert "lab unconfirmed" in row and row.endswith(" To be confirmed |")
    section = guide.split("## Week 4\n")[1].split("## Week 5\n")[0]
    assert "Compare the two mount sources." in section
    assert "Learning goal still to be confirmed" in section
    assert "Lab exercises still to be confirmed" in section
