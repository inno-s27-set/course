"""Check CDR generation and validation independently of the other catalogues."""
from shutil import copytree

import pytest

from plans import export_nickel
from render.render_decision_records import HELPERS, generate


@pytest.fixture
def source(tmp_path):
    (tmp_path / "contracts.ncl").write_text(f'import "{HELPERS.parent}/contracts.ncl"')
    folder = copytree(HELPERS.parent / "course-decisions", tmp_path / "course-decisions")
    return folder / "cdr/live-defense.ncl"


def test_regenerate_decision_and_index(tmp_path, source):
    generate(tmp_path, check=True)
    page = source.with_suffix(".md")
    guide = source.parents[1] / "README.md"
    original = page.read_text()
    source.write_text(source.read_text().replace("Check individual reasoning", "Assess reasoning"))
    with pytest.raises(ValueError, match="Stale .*live-defense.md"):
        generate(tmp_path, check=True)
    assert page.read_text() == original
    generate(tmp_path)
    assert "# CDR:live-defense · Assess reasoning" in page.read_text()
    assert "[CDR:live-defense](cdr/live-defense.md)" in guide.read_text()
    assert "Assess reasoning" in guide.read_text()
    generate(tmp_path, check=True)


def test_inactive_decision_moves_between_tables(tmp_path, source):
    guide = source.parents[1] / "README.md"
    link = "[CDR:live-defense](cdr/live-defense.md)"
    original = source.read_text()
    source.write_text(original.replace("  key =", "  active = false,\n  key =", 1))
    generate(tmp_path)
    active, inactive = guide.read_text().split("## Inactive decisions")
    assert link not in active
    assert link in inactive
    source.write_text(original)
    generate(tmp_path)
    active, inactive = guide.read_text().split("## Inactive decisions")
    assert link in active
    assert link not in inactive


def test_each_source_applies_contract(source):
    for path in source.parent.glob("*.ncl"):
        path.write_text(path.read_text().replace('key = "', 'id = "CMP:wrong", key = "', 1))
        with pytest.raises(ValueError, match=path.name):
            export_nickel(path)


def test_decision_identity(source):
    source.write_text(source.read_text().replace('key = "live-defense"', 'id = "CDR:another-key", key = "live-defense"'))
    with pytest.raises(ValueError, match=source.name):
        export_nickel(source)


def test_decision_filename(tmp_path, source):
    source.rename(source.with_name("another-key.ncl"))
    with pytest.raises(ValueError, match="ID, key and filename"):
        generate(tmp_path)


def test_index_only_drift(tmp_path, source):
    guide = source.parents[1] / "README.md"
    original = guide.read_text()
    status = "Current exam direction, capacity unverified"
    source.write_text(source.read_text().replace(status, "Under review"))
    with pytest.raises(ValueError, match=r"Stale .*README\.md"):
        generate(tmp_path, check=True)
    assert guide.read_text() == original
    generate(tmp_path)
    assert "Under review" in guide.read_text()
    assert status not in guide.read_text()
    generate(tmp_path, check=True)


@pytest.mark.parametrize("check", [True, False])
def test_duplicate_index_markers_leave_guide_intact(tmp_path, source, check):
    guide = source.parents[1] / "README.md"
    original = guide.read_text()
    ambiguous = original.replace("<!-- Course-Decisions -->",
                                 "<!-- Course-Decisions -->\n\nKeep this text.\n\n<!-- Course-Decisions -->")
    guide.write_text(ambiguous)
    with pytest.raises(ValueError, match="Duplicate decision index markers"):
        generate(tmp_path, check=check)
    assert guide.read_text() == ambiguous
