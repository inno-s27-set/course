"""Check pain point contracts and regeneration of the catalogue."""
import re
from shutil import copy, copytree

import pytest

from plans import export_nickel
from render.render_pain_point_records import HELPERS, generate


@pytest.fixture
def source(tmp_path):
    copy(HELPERS.parent / "contracts.ncl", tmp_path)
    copy(HELPERS.parent / "catalog-contracts.ncl", tmp_path)
    copy(HELPERS.parent / "registry-ids.ncl", tmp_path)
    folder = copytree(HELPERS.parent / "pain-points", tmp_path / "pain-points")
    return folder / "pp/setup-delays.ncl"


def test_regenerate_account_and_index(tmp_path, source):
    generate(tmp_path, check=True)
    guide = source.parents[1] / "README.md"
    original = guide.read_text()
    source.write_text(source.read_text().replace('"reported"', '"corroborated"'))
    with pytest.raises(ValueError, match="Stale .*setup-delays.md"):
        generate(tmp_path, check=True)
    generate(tmp_path)
    assert "status: corroborated" in source.with_suffix(".md").read_text()
    row = next(line for line in guide.read_text().splitlines() if line.startswith("| [PP:setup-delays]"))
    assert [cell.strip() for cell in row.split("|")[3:5]] == ["Previous SET", "corroborated"]
    assert guide.read_text().split("<!-- End pain-points -->")[1] == original.split("<!-- End pain-points -->")[1]
    guide.write_text(original)
    with pytest.raises(ValueError, match="Stale .*README.md"):
        generate(tmp_path, check=True)


@pytest.mark.parametrize("old,new", [
    ('key = "setup-delays"', 'id = "PP:other", key = "setup-delays"'),
    ('"reported"', '"pending"'),
    ('"Previous SET"', '"A|B"'),
])
def test_pain_point_contract(source, old, new):
    source.write_text(source.read_text().replace(old, new))
    with pytest.raises(ValueError, match=source.name):
        export_nickel(source)


def test_design_links_to_pain_points():
    design = HELPERS.parent
    records = generate(design, check=True)
    pages = {design / "pain-points/pp" / f"{record['key']}.md": ref
             for ref, record in records.items()}
    for path in design.rglob("*.md"):
        for label, target in re.findall(r"\[([^\]\n]+)\]\(([^)\n]+)\)", path.read_text()):
            has_id = label.startswith(("PP:", "PP-"))
            if "pain-points/pp/" not in target and not has_id:
                continue
            page = (path.parent / target.partition("#")[0]).resolve()
            if not has_id and page.suffix == ".ncl":
                assert page.is_file(), f"{path}: missing source {target}"
                page = page.with_suffix(".md")
            assert page in pages, f"{path}: unknown pain point {target}"
            if has_id:
                assert label.partition(" · ")[0] == pages[page], f"{path}: {label} links to {target}"
