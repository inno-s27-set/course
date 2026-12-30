"""Check risk source validation, generated pages and review order."""
from shutil import copy, copytree

import pytest

from plans import export_nickel
from render.render_risk_records import HELPERS, generate, priority


@pytest.fixture
def source(tmp_path):
    copy(HELPERS.parent / "contracts.ncl", tmp_path)
    copy(HELPERS.parent / "catalog-contracts.ncl", tmp_path)
    copy(HELPERS.parent / "registry-ids.ncl", tmp_path)
    folder = copytree(HELPERS.parent / "risks", tmp_path / "risks")
    return folder / "risk/ai-dependency.ncl"


def test_regenerate_risk_and_index(tmp_path, source):
    generate(tmp_path, check=True)
    guide = source.parents[1] / "README.md"
    original = guide.read_text()
    source.write_text(source.read_text().replace('likelihood = "medium"', 'likelihood = "low"'))
    with pytest.raises(ValueError, match="Stale .*ai-dependency.md"):
        generate(tmp_path, check=True)
    generate(tmp_path)
    assert "likelihood: low" in source.with_suffix(".md").read_text()
    row = next(line for line in guide.read_text().splitlines() if line.startswith("| [RISK:ai-dependency]"))
    assert [cell.strip() for cell in row.split("|")[4:7]] == ["High", "Low", "3"]
    guide.write_text(original)
    with pytest.raises(ValueError, match="Stale .*README.md"):
        generate(tmp_path, check=True)


@pytest.mark.parametrize("old,new", [
    ('key = "ai-dependency"', 'id = "RISK:other", key = "ai-dependency"'),
    ('"medium"', '"unknown"'),
    ('"open"', '"pending"'),
])
def test_risk_contract(source, old, new):
    source.write_text(source.read_text().replace(old, new))
    with pytest.raises(ValueError, match=source.name):
        export_nickel(source)


def test_review_order():
    records = [
        dict(key="a", status="monitoring", impact="high", likelihood="high"),
        dict(key="b", status="open", impact="medium", likelihood="high"),
        dict(key="c", status="open", impact="high", likelihood="medium"),
        dict(key="d", status="open", impact="high", likelihood="high"),
    ]
    assert [r["key"] for r in sorted(records, key=priority)] == ["d", "c", "b", "a"]


@pytest.mark.parametrize("link, error", [
    ("[review](risk/missing.md)", "unknown risk RISK:missing"),
    ("[RISK:ai-dependency](risk/ta-queues.md)", "link label RISK:ai-dependency points to RISK:ta-queues"),
])
def test_invalid_coverage_link(tmp_path, source, link, error):
    guide = source.parents[1] / "README.md"
    guide.write_text(guide.read_text() + f"\n{link}\n")
    for check in (True, False):
        with pytest.raises(ValueError, match=error):
            generate(tmp_path, check=check)


def test_frontmatter_preserves_strings(tmp_path, source):
    source.write_text(source.read_text().replace('"Lab instructor"', '"Lead: Exams #1"')
                      .replace('"S27"', '"2027-01-11"'))
    generate(tmp_path)
    header = source.with_suffix(".md").read_text().split("---")[1]
    assert 'owner: "Lead: Exams #1"' in header
    assert 'iteration: "2027-01-11"' in header
