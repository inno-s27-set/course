"""Exercise every public teaching view with marked private quiz inputs."""
from copy import deepcopy
import json
import re

from competency_model import load_competencies
from course_evidence import CourseEvidence
from explorer import student
from export_explorer import build
from plans import HELPERS, PLANS, export_nickel, scheduled_checks
from render import (render_assessment, render_briefs, render_preparation, render_readiness,
                    render_revision, render_scope, render_tools, render_workload)
from simulate_workload import STUDY


def test_publication_boundary(monkeypatch):
    plans = deepcopy(CourseEvidence.load().plans)
    sentinel = "PRIVATE_QUIZ_30416"
    marked = set()
    for plan in plans.values():
        plan.update(student=sentinel, feedback="person@example.org", private_link="../../private/notes.md")
        for check in scheduled_checks(plan):
            # Public lab checkpoints intentionally include their teaching prompts.
            if check["kind"] != "Quiz":
                continue
            marked.add(check["id"])
            check.update(dict.fromkeys(("prompt", "expected", "hint", "student", "answers",
                                        "criteria", "ta-instructions", "credentials"), sentinel))
            for op in check["operations"]:
                op.update(action=sentinel, result=sentinel)
    assert marked
    course = CourseEvidence(plans)
    policy = load_competencies()
    monkeypatch.setattr(render_readiness, "load_plans", lambda root: plans)
    pages = [
        *render_scope.views(plans).values(),
        *(render_briefs.render(p) for p in plans.values()),
        *render_readiness.views().values(),
        render_assessment.render(course, policy),
        render_preparation.render(course.preparation),
        render_revision.render(course.preparation),
        render_workload.render_student(plans),
        render_workload.render(plans, export_nickel(STUDY / "scenarios.ncl")),
        render_tools.render(plans, policy, PLANS),
    ]
    for page in pages:
        for private in (sentinel, "person@example.org", "../../private/notes.md"):
            assert private not in page
    student_html = (HELPERS.parents[1] / "students/views/explorer.html").read_text()
    embedded = re.search(r'id="dataset">(.*?)</script>', student_html, re.S)
    assert embedded and student.validate(embedded[1]) == json.loads(student.build(course))
    for private in (sentinel, "person@example.org", "../../private/notes.md"):
        assert private not in student_html
    html = (HELPERS.parent / "views/explorer.html").read_text()
    assert sentinel not in html
    embedded = re.search(r'<script type="application/json" id="dataset">(.*?)</script>', html, re.S)
    assert embedded
    data = json.loads(embedded[1])
    assert marked <= {c["id"] for c in data["checks"]}
    assert json.loads(build(course)) == data


def test_professional_mappings_and_entry_claims():
    course = CourseEvidence.load()
    data = json.loads(build(course))
    weeks = {k: p["id"] for k, p in course.plans.items()}
    with course.database() as db:
        expected = sorted((cmp, weeks.get(item, item)) for cmp, item in db.execute("SELECT cmp, item FROM mapping"))
    assert sorted((r["origin"], r["target"]) for r in data["relations"] if r["kind"] == "mapped") == expected
    aliases = {e["id"]: e["title"] for e in data["entities"] if e["kind"] == "unresolved"}
    assert sorted((b["week"], aliases.get(b["item"], b["item"]), b["scope"], b["source"])
                  for b in data["background"]) == sorted(
        (p["id"], b["item"] if isinstance(b["item"], str) else b["item"]["unresolved"], b["scope"], b["source"]) for p in course.plans.values()
        for b in p.get("inputs", {}).get("assumed", {}).get("background", []))


def test_student_revision_routes():
    students = HELPERS.parents[1] / "students"
    assert render_revision.OUTPUT == students / "revision.md"
    revision = render_revision.OUTPUT.read_text()
    intro, *weeks = revision.split("## Week ")
    assert len(weeks) == 11
    assert "30 minutes" in intro and "no homework" in intro
    assert "No particular topic or question is guaranteed" in intro
    for week, section in enumerate(weeks, 1):
        assert section.startswith(f"{week}\n")
        if week > 9:
            assert "There is no further regular quiz" in section
            continue
        assert f"Quiz {week} in session {week + 1}" in section
        assert re.findall(r"\]\(#week-(\d+)\)", section) == [str(i) for i in range(1, week)]
    assert "week 1 only" in weeks[0]
    assert "four questions from week 3" in weeks[2] and "one from any earlier week" in weeks[2]
    for page in ("faq.md", "quizzes.md"):
        assert "](revision.md#week-3)" in (students / page).read_text()
    assert "](../design/competencies/cmp/" in revision
    assert "](../wiki/" in revision
