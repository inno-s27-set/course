"""Keep learning goals, direct practice and assessed performance distinct."""
from pathlib import Path

from course_coverage import Event
from course_evidence import CourseEvidence
from plans import course_terms, wiki_term
from render.student_learning import knowledge, learning_pages, opportunities

from .support import unchanged_plans


def test_learning_routes_and_proposals():
    folder = Path("students/views")
    evidence = CourseEvidence(unchanged_plans())
    pages = learning_pages(evidence, folder)
    skills = pages[folder / "skills.md"]
    terms = pages[folder / "knowledge.md"]
    for record in evidence.records.values():
        for indicator in record["indicators"].values():
            assert f"### {indicator['action']}\n" in skills
    diagnosis = skills.split("### Explain why two causes fit the symptom\n")[1].split("### ")[0]
    assert "Proposed minimum at basic level" in diagnosis
    basic, target = diagnosis.split("**Intermediate**")
    assert "Independent in [Week 7](weeks.md#week-7)" in basic
    assert "**Evidence**" in basic and "**Evidence**" in target
    assert "No practice recorded at this level" in target
    assert "Target pending" in skills and "Guided in [Week 3]" in skills
    volume = terms.split("## [Named volume](../../wiki/containers/storage.md#named-volume)")[1].split("## ")[0]
    assert "**Recognize** · Proposed goal" in volume
    assert "**Explain** · Proposed goal" in volume
    assert "**Apply** · Other practice" in volume
    assert "(weeks.md#week-3)" in volume and "Learning goal pending" in terms
    for page in pages.values():
        assert "(../assessment.md)" in page
        assert all(token not in page for token in ("QUIZ-", "CHECK@", "LVL@", "TA.md", "labs/", "lectures/"))


def test_action_specific_practice_excludes_demonstrations_and_checks():
    ref = next(term for term in course_terms() if wiki_term(term)["title"] == "Named volume")

    def event(week, role, action, actor):
        return Event(ref, role, {"plan": f"PLAN-{week:02}", "actor": actor}, "PRIVATE",
                     actions=(action,), guidance="guided")

    weeks = opportunities([event(1, "introduce", "explain", "staff"),
                           event(2, "practise", "explain", "staff"),
                           event(3, "practise", "recognize", "student"),
                           event(4, "check", "explain", "student")])
    index = {"by-id": {ref: {"expectation": ["recognize", "explain"]}}}
    page = "\n".join(knowledge(index, weeks))
    assert "**Recognize** · Agreed goal · Guided in [Week 3](weeks.md#week-3)" in page
    assert "**Explain** · Agreed goal · No practice recorded." in page
    assert page.count("(weeks.md#week-") == 1 and "PRIVATE" not in page
