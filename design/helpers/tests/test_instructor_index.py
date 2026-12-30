"""Keep the editorial priorities tied to their published evidence."""
import re

from plans import HELPERS

DESIGN = HELPERS.parent
VIEWS = DESIGN / "views"
INDEX = (VIEWS / "README.md").read_text()


def rows(name):
    for line in (VIEWS / name).read_text().splitlines():
        if line.startswith("|"):
            yield [cell.strip() for cell in line.strip("|").split("|")]


def test_all_entry_points_reach_the_same_guides():
    destinations = {
        VIEWS / "README.md", DESIGN / "plans/README.md", DESIGN / "curriculum/README.md",
        DESIGN / "assessment/assessment.md", DESIGN / "revision.md",
        DESIGN / "helpers/README.md", DESIGN / "checks.md",
    }
    for page in [DESIGN.parent / "README.md", DESIGN / "README.md",
                 DESIGN / "plans/README.md", DESIGN / "curriculum/README.md"]:
        linked = {(page.parent / href).resolve()
                  for href in re.findall(r"\]\(([^)#]+)", page.read_text())}
        assert destinations - {page} <= linked, page
    for report in ("assessment", "preparation", "progression", "readiness",
                   "schedule", "tools", "workload"):
        assert f"]({report}.md)" in INDEX
    assert "](explorer.html)" in INDEX


def test_priorities_match_the_reports():
    preparation = [r for r in rows("preparation.md") if "](#week-" in r[0]]
    assert len(preparation) == 11 and all(r[1] == "0" for r in preparation)
    assert "No verified exercise preparation gaps across 11 weeks" in INDEX
    assert preparation[2][0] == "[3](#week-3)"
    assert preparation[2][3:] == ["74", "74"] and "All 74 demand paths" in INDEX

    readiness = (VIEWS / "readiness.md").read_text()
    weeks = [r for r in rows("readiness.md") if "](#week-" in r[0]]
    assert len(weeks) == 11 and all(r[-2:] == ["Unknown", "Unknown"] for r in weeks)
    assert "All 11 weeks lack recorded instructor reviews and timed walkthroughs" in INDEX
    partial = readiness.split("## Week 5\n")[1].split("## Week 6\n")[0]
    assert partial.count("incomplete checkpoint") == 4 and "four checkpoints" in INDEX

    scenarios = {r[1]: r[-1] for r in rows("workload.md") if r[0] == "3" and len(r) == 5}
    assert scenarios == {"Late rush": "6/9", "Six earlier checks": "9/9"}
    assert "6 of 9" in INDEX and "9 of 9" in INDEX
