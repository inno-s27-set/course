"""Check the assumption contract and generated pages and index."""
from shutil import copy, copytree

import pytest

from render.render_assumption_records import HELPERS, generate


@pytest.fixture
def source(tmp_path):
    copy(HELPERS.parent / "contracts.ncl", tmp_path)
    copy(HELPERS.parent / "catalog-contracts.ncl", tmp_path)
    copy(HELPERS.parent / "registry-ids.ncl", tmp_path)
    folder = copytree(HELPERS.parent / "assumptions", tmp_path / "assumptions")
    return folder / "asm/group-schedule.ncl"


def test_regenerate_assumption_and_index(tmp_path, source):
    generate(tmp_path, check=True)
    guide = source.parents[1] / "README.md"
    original = guide.read_text()
    source.write_text(source.read_text().replace('"unverified"', '"confirmed"').replace(
        "No verification result recorded.", "The timetable shows four slots."))
    with pytest.raises(ValueError, match="Stale .*group-schedule.md"):
        generate(tmp_path, check=True)
    generate(tmp_path)
    page = source.with_suffix(".md").read_text()
    assert "status: confirmed" in page
    assert "The timetable shows four slots." in page
    assert guide.read_text() == original.replace("TA assignments (unverified)", "TA assignments (confirmed)")
    guide.write_text(original)
    with pytest.raises(ValueError, match="Stale .*README.md"):
        generate(tmp_path, check=True)


@pytest.mark.parametrize("old,new", [
    ("group-schedule", "group_schedule"),
    ('key = "group-schedule"', 'id = "ASM:other", key = "group-schedule"'),
    ("group-schedule", "other"),
    ('"unverified"', '"pending"'),
    ("No verification result recorded.", " "),
    ("No verification result recorded.", "[ASM:undisclosed-help](prior-tool-experience.md)"),
])
def test_invalid_assumption(tmp_path, source, old, new):
    source.write_text(source.read_text().replace(old, new))
    with pytest.raises(ValueError, match="group-schedule"):
        generate(tmp_path)
