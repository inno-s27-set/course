"""Reconcile instructor timelines with direct scheduled occurrences."""
from collections import Counter
import re
from urllib.parse import unquote

import pytest

from course_evidence import CourseEvidence
from plans import CURRICULUM, heading_anchor
from render.progression import ROLES, occurrences
from render.progression_view import decision_label, progression_view


@pytest.fixture(scope="module")
def review():
    snapshot = CourseEvidence.load()
    return snapshot, progression_view(snapshot)


def test_every_direct_occurrence_and_week_survives_grouping(review):
    snapshot, page = review
    detailed = {p["id"] for p in snapshot.plans.values() if "activities" in p}
    expected = Counter()
    for row in occurrences(snapshot.scheduled, detailed):
        source, _, role, performance, help_text = row[2:-2].split(" | ")
        guidance = help_text.split(" · ")[0] if role in ("Practises", "Checks") else ""
        expected[source, role, performance.lower(), guidance] += 1
    actual = Counter()
    for row in page.splitlines():
        if not row.startswith(tuple(f"- {role} · " for role in ROLES.values())):
            continue
        fields, source = row[2:].split(" · [Week ")
        role, performance, *help_text = fields.split(" · ")
        guidance = help_text[0] if role in ("Practises", "Checks") else ""
        actual["[Week " + source, role, performance, guidance] += 1
    assert expected == actual
    assert expected
    for plan in snapshot.plans.values():
        week = plan["week"]
        totals = Counter()
        for (source, role, _, _), count in expected.items():
            if source.startswith(f"[Week {week} · "):
                totals[role] += count
        values = " | ".join(str(totals[role]) for role in ROLES.values())
        assert f"| [Week {week}](../plans/plan/{plan['id']}/evidence.md) | {values} |" in page


def test_pilot_cases_keep_requirements_practice_and_checks_distinct(review):
    _, page = review

    def item(anchor):
        return page.split(f"#{anchor})\n", 1)[1].split("\n### ", 1)[0]

    loopback = item("loopback-address")
    assert "Proposed · recognize" in loopback
    assert "No recognize practice mapped · Additional practice · explain" in loopback
    assert "Requires · apply · [Week 4" in loopback
    assert "Practises · explain · guided · [Week 4" in loopback
    assert "Checks · recognize · guided · [Week 4" in loopback
    volume = item("replacement-reuses-mounted-data")
    assert "No explain practice mapped" in volume
    assert "Check beyond expectation · apply" in volume
    assert volume.index("Checks · apply · guided · [Week 3") < volume.index("Checks · apply · independent · [Week 4")
    key = item("composite-key")
    assert "No apply check mapped" in key
    assert "Practises · explain, apply · guided · [Week 7" in key
    assert "Requires · apply · [Week 7" in key
    psql = page.split("### [Run a read-only query in psql]", 1)[1].split("\n### ", 1)[0]
    assert "Practises · intermediate · independent · [Week 7" in psql
    assert "Practises · basic · guided · [Week 7" in psql
    assert "Assessment levels unknown" in page


def test_incomplete_week_and_undecided_scope():
    snapshot = CourseEvidence({"draft": dict(id="PLAN-01", week=1)})
    snapshot.knowledge = {"by-id": {}}
    page = progression_view(snapshot)
    assert "PLAN-01/evidence.md) | 0 | 0 | 0 | 0 |" in page
    assert "No direct occurrence mapped." in page
    assert "Omitted" in page
    assert "confirmed gap" not in page
    assert decision_label({"expectation": "pending"}) == "Pending"
    assert decision_label({"expectation": "excluded"}) == "Excluded"
    assert decision_label({"expectation": ["apply"]}) == "Agreed · apply"


def test_progression_links(review):
    _, page = review
    for link in set(re.findall(r"\]\(([^)]+)\)", page)):
        path, _, anchor = link.partition("#")
        target = CURRICULUM.parent / "views" / unquote(path)
        if path:
            assert target.is_file(), link
        if anchor and (not path or path.startswith("../plans/")):
            content = target.read_text() if path else page
            assert anchor in {heading_anchor(line.lstrip("# ")) for line in content.splitlines()
                              if line.startswith("#")}, link
