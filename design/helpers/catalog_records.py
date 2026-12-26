"""Validate Nickel catalog sources and update their pages and marked index."""
import re

from plans import export_nickel


def page_link(directory=""):
    return re.compile(r"\[([^\]\n]+)\]\((?:\./)?" + re.escape(directory) + r"([^/)#]+)\.md(?:#[^)]*)?\)")


LOCAL_PAGE_LINK = page_link()


def load_records(folder, *, kind, prefix):
    records = {}
    keys = set()
    for path in sorted(folder.glob("*.ncl")):
        record = export_nickel(path, folder.parent / f"{kind}.ncl")
        if record["key"] in keys:
            raise ValueError(f"{path}: duplicate key {record['key']}")
        keys.add(record["key"])
        ref = record["id"]
        if ref in records:
            raise ValueError(f"{path}: duplicate ID {ref}")
        if ref != f"{prefix}:{record['key']}" or path.stem != record["key"]:
            raise ValueError(f"{path}: {kind} ID, key and filename must agree")
        records[ref] = record
    if not records:
        raise ValueError(f"No {kind} sources in {folder}")
    return records


def index_table(notice, rows):
    widths = [max(map(len, column)) for column in zip(*rows)]
    separator = ["-" * width for width in widths]
    lines = ["| " + " | ".join(cell.ljust(w) for cell, w in zip(row, widths)) + " |"
             for row in [rows[0], separator, *rows[1:]]]
    return notice + "\n\n" + "\n".join(lines)


def generate_records(folder, check, *, kind, prefix, render, index):
    catalog = folder.parent.name
    records = load_records(folder, kind=kind, prefix=prefix)
    pages = {folder / f"{record['key']}.md": render(ref, record) for ref, record in records.items()}
    if orphans := set(folder.glob("*.md")) - pages.keys():
        raise ValueError(f"Missing {kind} sources for {sorted(orphans)}")
    guide = folder.parent / "README.md"
    start, end = f"<!-- {catalog.title()} -->", f"<!-- End {catalog} -->"
    content = guide.read_text()
    if content.count(start) > 1 or content.count(end) > 1:
        raise ValueError(f"Duplicate {kind} index markers in {guide}")
    before, marker, rest = content.partition(start)
    _, closing, after = rest.partition(end)
    if not marker or not closing:
        raise ValueError(f"Missing {kind} index markers in {guide}")
    pages[guide] = before + "\n\n".join([start, index(records), end]) + after
    for path, content in pages.items():
        links = page_link(folder.name + "/") if path == guide else LOCAL_PAGE_LINK
        for label, key in links.findall(content):
            ref = f"{prefix}:{key}"
            if label.startswith(f"{prefix}:") and label.partition(" · ")[0] != ref:
                raise ValueError(f"{path}: link label {label} points to {ref}")
            if ref not in records:
                raise ValueError(f"{path}: unknown {kind} {ref}")

    for path, content in pages.items():
        if check:
            if not path.is_file() or path.read_text() != content:
                raise ValueError(f"Stale {path}. Regenerate with render_{kind}_records.py")
        else:
            path.write_text(content)
    return records
