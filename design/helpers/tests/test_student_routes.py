"""Follow handbook links as a reader with only the published course files."""
from functools import cache
import json
import re
from urllib.parse import unquote

from plans import HELPERS, heading_anchor

ROOT = HELPERS.parents[1]
STUDENTS = ROOT / "students"
VIEWS = STUDENTS / "views"
LINK = re.compile(r"\[([^\]]*)\]\(([^)]+)\)")


@cache
def anchors(page):
    text = page.read_text()
    headings = re.findall(r"^#+ (.+)$", text, re.M)
    return {heading_anchor(LINK.sub(r"\1", h)) for h in headings} | set(re.findall(r'id="([^"]+)"', text))


def follow(source, href):
    path, _, fragment = unquote(href).partition("#")
    target = (source.parent / path).resolve() if path else source
    assert target.is_file(), (source, href)
    if source.is_relative_to(STUDENTS):
        assert target.relative_to(ROOT).parts[0] in {"students", "design", "wiki", "syllabus.md", "README.md"}, href
    if fragment:
        assert fragment in anchors(target), (source, href)
    return target


def test_entry_routes():
    def walk(*steps):
        page = ROOT / "README.md"
        for href in ("students/README.md", *steps):
            assert f"]({href})" in page.read_text(), (page, href)
            page = follow(page, href)

    walk("setup.md#before-class")
    for href in ("labs.md#when-a-partner-is-absent-or-still-working",
                 "submissions.md#fix-a-problem-and-try-again",
                 "submissions.md#if-the-site-or-checker-is-down",
                 "revision.md#week-3", "practice.md#which-shipping-repair-would-you-defend",
                 "exam.md#defend-a-changed-case"):
        walk("faq.md", href)
    walk("faq.md", "schedule.md", "views/weeks.md#week-3")


def test_handbook_and_incoming_links():
    for source in STUDENTS.rglob("*.md"):
        for _, href in LINK.findall(source.read_text()):
            follow(source, href)

    design = ROOT / "design"
    assert not (design / "revision.md").exists()
    owners = {design / name for name in ("assessment/assessment.md", "assessment/exam.md",
                                         "delivery/collaboration.md", "delivery/independent-work.md")}
    for folder in (design, ROOT / "assessment", ROOT / "labs", ROOT / "lectures"):
        for source in folder.rglob("*.md"):
            for _, href in LINK.findall(source.read_text()):
                if not any(s in href for s in ("students/", "revision.md", "assessment.md",
                                                "exam.md", "collaboration.md", "independent-work.md")):
                    continue
                if "://" in href:
                    continue
                target = (source.parent / href.split("#")[0]).resolve()
                assert target != design / "revision.md", source
                if target.is_relative_to(STUDENTS) or target in owners:
                    follow(source, href)
    assert "](../../students/quizzes.md#practice-example-for-session-8)" in (
        design / "assessment/assessment.md").read_text()
    assert "assessment.md#example-report-entry-for-week-2)" in (
        design / "plans/plan/PLAN-02/evidence.md").read_text()
    # The pinned exam procedure still uses the staff page as its entry point.
    assert "](../design/assessment/exam.md)" in (ROOT / "assessment/exam.md").read_text()
    assert "](../../students/exam.md)" in (design / "assessment/exam.md").read_text()


def test_download_matches_handbook():
    page = VIEWS / "explorer.html"
    data = json.loads(re.search(r'id="dataset">(.*?)</script>', page.read_text(), re.S)[1])
    guide = (VIEWS / "weeks.md").read_text().split("## Week ")[1:]
    assert len(guide) == len(data["weeks"]) == 11
    for n, (section, week) in enumerate(zip(guide, data["weeks"], strict=True), 1):
        assert section.startswith(f"{n}\n") and n == week["number"]
        for text in (week["goal"], week["problem"], *week["exercises"]):
            assert " ".join(text.split()) in " ".join(section.split()), (n, text)
        for field in ("guide", "revision"):
            follow(page, week[field])
        assert f"]({week['revision']})" in section
    for item in data["items"]:
        for field in ("resource", "procedure"):
            if item[field]:
                follow(page, item[field])

    for title, filename, marker, kind, number in (
        ("Named volume", "topics", "[Named volume]", "Practice", 3),
        ("Docker", "tools", "## [Docker]", "Reuse", 3),
        ("Explain why two causes fit the symptom", "skills", "### Explain why two causes fit", "Independent", 7),
    ):
        item = next(i for i in data["items"] if i["title"] == title)
        assert any(a["item"] == item["id"] and a["week"] == f"PLAN-{number:02}" and a["kind"] == kind
                   for a in data["activities"])
        block = (VIEWS / f"{filename}.md").read_text().split(marker)[1].split("\n#")[0]
        if filename == "topics":
            block = block.splitlines()[0]
        assert any(kind in line and f"(weeks.md#week-{number})" in line for line in block.splitlines())
