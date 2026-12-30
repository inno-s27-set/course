"""Check threshold of success goal contracts and regeneration of the catalogue."""
import re
from shutil import copy, copytree

import pytest

from plans import export_nickel
from render.render_tos_records import HELPERS, generate


@pytest.fixture
def source(tmp_path):
    copy(HELPERS.parent / "contracts.ncl", tmp_path)
    copy(HELPERS.parent / "catalog-contracts.ncl", tmp_path)
    copy(HELPERS.parent / "registry-ids.ncl", tmp_path)
    folder = copytree(HELPERS.parent / "threshold-of-success", tmp_path / "threshold-of-success")
    return folder / "tos/cohort-attainment.ncl"


def test_regenerate_goal_and_index(tmp_path, source):
    generate(tmp_path, check=True)
    guide = source.parents[1] / "README.md"
    original = guide.read_text()
    source.write_text(source.read_text().replace('"proposed"', '"mandatory"'))
    with pytest.raises(ValueError, match="Stale .*cohort-attainment.md"):
        generate(tmp_path, check=True)
    generate(tmp_path)
    assert "status: mandatory" in source.with_suffix(".md").read_text()
    assert "## Proposed goal" not in source.with_suffix(".md").read_text()
    row = next(line for line in guide.read_text().splitlines() if line.startswith("| [TOS:cohort-attainment]"))
    assert [cell.strip() for cell in row.split("|")[3:5]] == ["S27", "mandatory"]
    assert guide.read_text().split("<!-- End threshold-of-success -->")[1] == original.split("<!-- End threshold-of-success -->")[1]
    guide.write_text(original)
    with pytest.raises(ValueError, match="Stale .*README.md"):
        generate(tmp_path, check=True)


@pytest.mark.parametrize("old,new", [
    ('key = "cohort-attainment"', 'id = "TOS:other", key = "cohort-attainment"'),
    ('"proposed"', '"pending"'),
    ('"S27"', '"A|B"'),
])
def test_tos_contract(source, old, new):
    source.write_text(source.read_text().replace(old, new))
    with pytest.raises(ValueError, match=source.name):
        export_nickel(source)


def test_design_links_to_goals():
    design = HELPERS.parent
    records = generate(design, check=True)
    pages = {design / "threshold-of-success/tos" / f"{record['key']}.md": ref
             for ref, record in records.items()}
    for path in design.rglob("*.md"):
        for label, target in re.findall(r"\[([^\]\n]+)\]\(([^)\n]+)\)", path.read_text()):
            has_id = label.startswith(("TOS:", "TOS-"))
            if "threshold-of-success/tos/" not in target and not has_id:
                continue
            page = (path.parent / target.partition("#")[0]).resolve()
            if not has_id and page.suffix == ".ncl":
                assert page.is_file(), f"{path}: missing source {target}"
                page = page.with_suffix(".md")
            assert page in pages, f"{path}: unknown threshold of success goal {target}"
            if has_id:
                assert label.partition(" · ")[0] == pages[page], f"{path}: {label} links to {target}"
