"""Render the student wiki and author registry from a standalone wiki checkout."""
import argparse
import json
import os
from pathlib import Path
import posixpath
import re
import sys
import tempfile

from nickel import NickelException, run as nickel_run

ROOT = Path(__file__).resolve().parent


def generated_notice(renderer, *sources, nickel=False, subject="file"):
    """Shared by the standalone wiki and course renderers."""
    source = ", ".join(sources)
    imports = "their" if len(sources) > 1 or "*" in source else "its"
    lines = [f"This {subject} is generated. Do not edit it directly.",
             f"Edit {source} or {imports} imports instead.",
             f"Regenerate with {renderer}."]
    if nickel:
        return "\n".join("# " + line for line in lines)
    return "\n".join(["<!--", *lines, "-->"])


def nickel(expression, root):
    # py-nickel searches the process cwd before import_paths, unlike the
    # former subprocess whose cwd was root; run from root to preserve that.
    cwd = Path.cwd()
    try:
        os.chdir(root)
        return json.loads(nickel_run(expression, import_paths=[str(root)]))
    except NickelException as error:
        print(re.sub(r"\x1b\[[0-9;]*m", "", str(error)).rstrip(), file=sys.stderr)
        raise SystemExit(1) from error
    finally:
        os.chdir(cwd)


def registry_bindings(articles, spec, root):
    # Inspect only the outer fields. Links may refer to the registry being built.
    fields = nickel(f"std.array.map (fun s => std.record.fields s.load) {articles}", root)
    names = [path.removesuffix(".ncl") for path in spec["articles"]]
    # NLS can follow references through explicit records but loses dotted definitions.
    records = {}
    for name, groups in zip(names, fields, strict=True):
        records.setdefault("topics", {})[name] = f'import {json.dumps(name + ".ncl")}'
        for group in groups:
            if group in ("id", "article"):
                continue
            if group not in ("concepts", "principles", "tools"):
                raise ValueError(f"{name}: unexpected field {group}")
            records.setdefault(group, {})[name] = f"topics.{json.dumps(name)}.{group}"
    for source in spec["examples"]:
        name = source.removeprefix("examples/").removesuffix(".ncl")
        records.setdefault("examples", {})[name] = f"import {json.dumps(source)}"

    lines = [generated_notice("build.py", "wiki/wiki.ncl", "wiki/**/*.ncl", nickel=True), "{"]

    for group, entries in records.items():
        lines.append(f"  {group} = {{")
        for name, value in entries.items():
            lines.append(f"    {json.dumps(name)} = {value},")
        lines.append("  },")
    return "\n".join([*lines, "}", ""])


def check_registry(actual, expected, path="r"):
    if actual == expected:
        return
    if isinstance(actual, dict) and isinstance(expected, dict):
        for key in sorted(actual.keys() | expected.keys()):
            field = f"{path}.{key}"
            if key not in actual:
                raise ValueError(f"{field}: missing named field for published term")
            if key not in expected:
                raise ValueError(f"{field}: named field missing from published article")
            check_registry(actual[key], expected[key], field)
    else:
        raise ValueError(f"{path}: registry value differs from published article")


def load(root=None):
    root = ROOT if root is None else root
    spec = nickel('import "wiki.ncl"', root)

    def sources(paths, prefix=""):
        items = []
        for source in paths:
            path = root / source
            if path.resolve() != path:
                raise ValueError(f"Invalid article path: {source}")
            name = source.removeprefix(prefix).removesuffix(".ncl")
            items.append(f'{{name = "{name}", load = import "{source}"}}')
        return "[\n  " + ",\n  ".join(items) + ",\n]" if items else "[]"

    articles_expr = sources(spec["articles"])
    examples_expr = sources(spec["examples"], "examples/")
    catalog = f'(import "catalog.ncl") {articles_expr} {examples_expr}'
    # Resolve imports against fresh bindings even on a first build or --check.
    with tempfile.TemporaryDirectory() as directory:
        stage = Path(directory)
        for name in ["contracts.ncl", "catalog.ncl", *spec["articles"], *spec["examples"]]:
            dest = stage / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes((root / name).read_bytes())
        registry = stage / "registry.ncl"
        registry.write_text("{}")
        bindings = registry_bindings(articles_expr, spec, stage)
        registry.write_text(bindings)
        model = nickel(catalog, stage)
        actual = nickel('import "registry.ncl"', stage)
        check_registry(actual, model["registry"])
    articles = {item["topic"]: item["article"] for item in model["articles"]}
    known_terms = {entry["id"] for entry in model["entries"]}
    for topic in model["topics"]:
        for ref in topic["members"]:
            if ref not in known_terms:
                raise ValueError(f'{topic["id"]}: unknown member {ref}')
    known_topics = {topic["id"] for topic in model["topics"]}
    for example in model["examples"]:
        for ref in example["topics"]:
            if ref not in known_topics:
                raise ValueError(f'{example["id"]}: unknown topic {ref}')
        for ref in example["terms"]:
            if ref not in known_terms or not ref.startswith(("CONCEPT@", "PRIN@")):
                raise ValueError(f'{example["id"]}: expected a concept or principle, got {ref}')
    terms = {}
    keys = set()
    for entry in model["entries"]:
        term = entry["section"]
        if not term.get("course_term"):
            continue
        ref = entry["id"]
        kind, key = term["kind"], term["key"]
        if (kind, key) in keys:
            raise ValueError(f"duplicate key {key} among course {kind}s")
        keys.add((kind, key))
        terms[ref] = {**term, "page": entry["page"]}
    return {**spec, **model, "bindings": bindings, "course_terms": terms, "articles": articles}


def slug(heading):
    return re.sub(r"[^\w -]", "", heading.lower()).replace(" ", "-")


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
    blocks.append("[Worked examples](examples/README.md)")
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
    separator = "\n\n" if block else "\n"
    text = f"**Example{context}.**{separator}{body}"
    return "\n".join("> " + line if line else ">" for line in text.splitlines())


def page_link(entry, directory):
    return f'[{entry["title"]}]({posixpath.relpath(entry["page"], directory)})'


def render(spec):
    terms = {e["id"]: {**e["section"], "page": e["page"]} for e in spec["entries"]}
    pages = {"README.md": index_page(spec["index"], terms, spec["topics"])}
    topics = {t["id"]: t for t in spec["topics"]}
    backlinks = {}
    items = []
    for example in spec["examples"]:
        items.append("- " + page_link(example, "examples"))
        for ref in example["topics"] + example["terms"]:
            backlinks.setdefault(ref, []).append(example)
        blocks = ["# " + example["title"], example["body"],
                  "Topics · " + " · ".join(page_link(topics[r], "examples") for r in example["topics"]),
                  "Terms · " + " · ".join(link(terms[r], directory="examples") for r in example["terms"]),
                  "[All worked examples](README.md)"]
        pages[example["page"]] = "\n\n".join(blocks) + "\n"
    pages["examples/README.md"] = ("# Worked examples\n\n" + "\n".join(items)
                                   + "\n\n[All topics](../README.md#topics)\n")
    term_ids = {(term["page"], term["key"]): ref for ref, term in terms.items()}
    for entry in spec["topics"]:
        topic = entry["id"].removeprefix("TOPIC:")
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
            if "key" in section:
                ref = term_ids[entry["page"], section["key"]]
                if ref in backlinks:
                    blocks.append("Worked examples · " + " · ".join(
                        page_link(e, directory) for e in backlinks[ref]))
        shared = []
        for ref in entry["members"]:
            if terms[ref]["page"] != entry["page"]:
                shared.append(link(terms[ref], directory=directory))
        if shared:
            blocks.append("Shared terms · " + " · ".join(shared))
        if entry["id"] in backlinks:
            blocks.extend(["## Worked examples", "\n".join(
                "- " + page_link(e, directory) for e in backlinks[entry["id"]])])
        if article.get("footer", True):
            home = posixpath.relpath("README.md", directory)
            blocks.append(f'[{spec["footer"]}]({home}#concepts)')
        pages[topic + ".md"] = "\n\n".join(blocks) + "\n"
    indexes = {
        "README.md": ("wiki/README.ncl", "wiki/wiki.ncl"),
        "examples/README.md": ("wiki/wiki.ncl", "wiki/examples/*.ncl"),
    }
    for name, page in pages.items():
        sources = indexes.get(name, ("wiki/" + name.removesuffix(".md") + ".ncl",))
        pages[name] = generated_notice("build.py", *sources) + "\n\n" + page
    return pages, spec["bindings"]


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
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(text.encode())
    if stale:
        parser.error("Stale generated files: " + ", ".join(stale))


if __name__ == "__main__":
    main()
