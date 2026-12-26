"""Check constraint metadata, identities and generated Markdown."""
import shutil

import pytest

from render.render_constraint_records import HELPERS, generate


@pytest.fixture
def catalog(tmp_path):
    shutil.copy(HELPERS.parent / "contracts.ncl", tmp_path)
    shutil.copytree(HELPERS.parent / "constraints", tmp_path / "constraints")
    return tmp_path


def test_constraint_pages_and_index(catalog):
    records = generate(catalog, check=True)
    folder = catalog / "constraints"
    assert "origin" not in records["CON:practice_forks"]
    assert "Personal forks for practice labs (retired)" in (folder / "README.md").read_text()
    source = folder / "con/entry_skills.ncl"
    source.write_text(source.read_text().replace("Entry skills", "Prior skills"))
    with pytest.raises(ValueError, match="Stale .*entry_skills.md"):
        generate(catalog, check=True)
    generate(catalog)
    page = source.with_suffix(".md").read_text()
    assert records["CON:entry_skills"]["origin"] == "given"
    assert page.startswith("<!--\nThis file is generated.")
    assert "# CON:entry_skills · Prior skills" in page
    assert "[CON:entry_skills](con/entry_skills.md) — Prior skills" in (folder / "README.md").read_text()
    generate(catalog, check=True)


@pytest.mark.parametrize(("before", "after"), [
    ('origin = "given",', ''),
    ('origin = "given"', 'origin = "other"'),
    ('status = "active"', 'status = "proposed"'),
    ('CON:entry_skills', 'CON:other'),
    ('tool_learning_time.md', 'missing.md'),
])
def test_invalid_constraint(catalog, before, after):
    source = catalog / "constraints/con/entry_skills.ncl"
    source.write_text(source.read_text().replace(before, after))
    with pytest.raises(ValueError, match="entry_skills"):
        generate(catalog)
