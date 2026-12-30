"""Keep student lookup tied to actions rather than membership or checks."""
from pathlib import Path

from course_evidence import CourseEvidence
from plans import wiki_catalog
from render.student_lookup import lookup_pages, tools, wiki_link

from .support import unchanged_plans


def test_named_volume_and_docker_reuse():
    folder = Path("students/views")
    pages = lookup_pages(CourseEvidence(unchanged_plans()), folder)
    topics, operations = pages[folder / "topics.md"], pages[folder / "tools.md"]
    volume = next(line for line in topics.splitlines() if "[Named volume]" in line)
    assert "../../wiki/containers/storage.md#named-volume" in volume
    assert "Practice" in volume and "(weeks.md#week-3)" in volume
    assert "(../revision.md#week-3)" in volume
    docker = operations.split("## [Docker]")[1].split("## ")[0]
    assert "check-the-running-service" in docker
    assert "**Student use** · [Week 1]" in docker
    assert "**Reuse** · [Week 3]" in docker and "mount" in docker
    for page in pages.values():
        assert "[Weekly guide](weeks.md)" in page
        assert all(key not in page for key in ("QUIZ-", "CHECK@", "LVL@", "labs/", "lectures/"))


def test_demo_and_reference_do_not_establish_practice():
    catalogue = wiki_catalog()
    ref = next(e["id"] for e in catalogue["entries"] if e["section"]["title"] == "Docker")
    plans = {"demo": {"week": 2, "lecture": {"demonstrated-tools": [ref]},
                      "checks": [{"operations": [{"action": "PRIVATE"}]}]}}
    page = "\n".join(tools(catalogue, plans))
    docker = page.split("## [Docker]")[1].split("## ")[0]
    assert "**Demonstration** · [Week 2]" in docker and "No student practice recorded" in docker
    assert "PRIVATE" not in page and "**Student use**" not in page
    assert wiki_link("Missing", "unreleased.md") == "Missing (reference unavailable)"
    assert wiki_link("Missing", "database.md", "#unreleased") == "Missing (reference unavailable)"
