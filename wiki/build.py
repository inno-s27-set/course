"""Render the student wiki and author registry from a standalone wiki checkout."""
import argparse
import json
from pathlib import Path
import posixpath
import re
import subprocess

ROOT = Path(__file__).resolve().parent


def nickel(expression, root):
    result = subprocess.run(["nickel", "export"], input=expression, cwd=root,
                            text=True, stdout=subprocess.PIPE)
    if result.returncode:
        raise SystemExit(result.returncode)
    return json.loads(result.stdout)


def load(root=None):
    root = ROOT if root is None else root
    spec = nickel('import "wiki.ncl"', root)
    sources = []
    for source in spec["articles"]:
        path = root / source
        if path.resolve() != path:
            raise ValueError(f"Invalid article path: {source}")
        topic = source.removesuffix(".ncl")
        sources.append(f'{{topic = "{topic}", load = import "{source}"}}')
    model = nickel('(import "catalog.ncl") [' + ", ".join(sources) + "]", root)
    articles = {item["topic"]: item["article"] for item in model["articles"]}
    known_terms = {entry["id"] for entry in model["entries"]}
    for topic in model["topics"]:
        for ref in topic["members"]:
            if ref not in known_terms:
                raise ValueError(f'{topic["id"]}: unknown member {ref}')
    terms = {}
    keys = set()
    for entry in model["entries"]:
        term = entry["section"]
        if not term.get("course_term"):
            continue
        ref = entry["id"]
        kind, key = term["kind"], term["key"]
        if kind not in ("concept", "principle"):
            raise ValueError(f"{ref}: expected a concept or principle")
        if (kind, key) in keys:
            raise ValueError(f"duplicate key {key} among course {kind}s")
        keys.add((kind, key))
        terms[ref] = {**term, "page": entry["page"]}
    return {**spec, **model, "course_terms": terms, "articles": articles}


def slug(heading):
    return re.sub(r"[^\w -]", "", heading.lower()).replace(" ", "-")


def format_registry(entries):
    lines = ["{"]
    for entry in entries:
        group, *fields = entry["path"]
        path = ".".join(json.dumps(part) for part in fields)
        lines.append(f'  {group}.{path} = "{entry["id"]}",')
    return "\n".join(lines + ["}", ""])


def link(term, aliases=False, directory="."):
    page = posixpath.relpath(term["page"], directory)
    target = page + "#" + term.get("target", term["key"])
    label = f'[{term["title"]}]({target})'
    if aliases and term.get("aliases"):
        label += " (" + ", ".join(term["aliases"]) + ")"
    return label


def index_page(index, terms, topics):
    blocks = ["# " + index["title"], index["introduction"]]
    blocks.extend(["## Topics", "\n".join(
        f'- [{topic["title"]}]({topic["page"]})' for topic in topics)])
    for kind in index["groups"]:
        items = []
        for term in terms.values():
            if term["kind"] == kind:
                item = "- " + link(term, aliases=True)
                if "question" in term:
                    item += " — " + term["question"]
                items.append(item)
        blocks.extend(["## " + index["groups"][kind], "\n".join(items)])
    blocks.append("## " + index["symptoms"])
    blocks.append("\n".join(f'- [{p["label"]}]({p["target"]}) {p["detail"]}'
                            for p in index["problems"]))
    return "\n\n".join(blocks + [index["footer"]]) + "\n"


def inline_example(example):
    context = " — " + example["context"] if "context" in example else ""
    body = example["body"]
    # Keep block markers at the beginning of their own quoted line.
    block = re.match(r" {0,3}(?:`{3,}|~{3,}|>|#{1,6}\s|(?:[-+*]|\d{1,9}[.)])\s|    |\t)", body)
    separator = "\n\n" if block else " "
    text = f"**Example{context}.**{separator}{body}"
    return "\n".join("> " + line if line else ">" for line in text.splitlines())


def render(spec):
    terms = {e["id"]: {**e["section"], "page": e["page"]} for e in spec["entries"]}
    pages = {"README.md": index_page(spec["index"], terms, spec["topics"])}
    for entry in spec["topics"]:
        topic = entry["id"].removeprefix("TOPIC/")
        article = spec["articles"][topic]
        directory = posixpath.dirname(topic) or "."
        blocks = []
        for level, section in enumerate([article, *article["sections"]]):
            heading = section.get("heading", section["title"])
            if "key" in section and "target" not in section and section["key"] != slug(heading):
                blocks.append(f'<a id="{section["key"]}"></a>')
            blocks.append(("## " if level else "# ") + heading)
            if "definition" in section:
                blocks.append(section["definition"])
            examples = section.get("examples", [])
            if "introduction" in section:
                blocks.append(section["introduction"])
            blocks.extend(inline_example(example) for example in examples)
            if "body" in section:
                if section.get("continue_paragraph") and not examples:
                    blocks[-1] += "\n" + section["body"]
                else:
                    blocks.append(section["body"])
            related = []
            for ref in section.get("related", []):
                if ref not in terms:
                    raise ValueError(f"{topic}: unknown term {ref}")
                related.append(link(terms[ref], directory=directory))
            if related:
                blocks.append(spec["related"] + " · " + " · ".join(related))
        shared = []
        for ref in entry["members"]:
            if terms[ref]["page"] != entry["page"]:
                shared.append(link(terms[ref], directory=directory))
        if shared:
            blocks.append("Shared terms · " + " · ".join(shared))
        if article.get("footer", True):
            home = posixpath.relpath("README.md", directory)
            blocks.append(f'[{spec["footer"]}]({home}#concepts)')
        pages[topic + ".md"] = "\n\n".join(blocks) + "\n"
    return pages, format_registry(spec["entries"] + spec["topics"])


def validate_links(pages, assets):
    anchors = {}
    for name, page in pages.items():
        headings = re.findall(r"^#+ (.+)$", page, re.M)
        anchors[name] = {slug(h) for h in headings}
        anchors[name].update(re.findall(r'<a id="([^"]+)">', page))
    for name, page in pages.items():
        for target in re.findall(r"\]\(([^)]+)\)", page):
            path, _, anchor = target.partition("#")
            path = posixpath.normpath(posixpath.join(posixpath.dirname(name), path)) if path else name
            if path in assets and not anchor:
                continue
            if path not in pages or (anchor and anchor not in anchors[path]):
                raise ValueError(f"{name}: broken link {target}")


def student_files(spec, pages):
    pages = {**pages, "CONTRIBUTING.md": (ROOT / "CONTRIBUTING.md").read_text()}
    files = {name: page.encode() for name, page in pages.items()}
    for name in spec["assets"]:
        path = ROOT / name
        if not name.startswith("assets/") or ".." in path.parts or path.resolve() != path:
            raise ValueError(f"Invalid asset path: {name}")
        files[name] = path.read_bytes()
    validate_links(pages, spec["assets"])
    return files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--export", type=Path, metavar="NEW_DIRECTORY")
    args = parser.parse_args()
    spec = load()
    pages, bindings = render(spec)
    files = student_files(spec, pages)
    if args.export:
        args.export.mkdir(parents=True)
        for name, data in files.items():
            dest = args.export / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(data)
        return
    stale = []
    for name, text in {**pages, "registry.ncl": bindings}.items():
        path = ROOT / name
        if args.check:
            if not path.is_file() or path.read_bytes() != text.encode():
                stale.append(name)
        else:
            path.write_bytes(text.encode())
    if stale:
        parser.error("Stale generated files: " + ", ".join(stale))


if __name__ == "__main__":
    main()
