"""Generate student exercise READMEs, check them or stage a standalone release."""
if not __package__:
    import _bootstrap

import argparse
from pathlib import Path
from shutil import copy2

from labs import lab_contract, load_lab
from plans import HELPERS, checkpoint_lines, exercise_slug, export_nickel, generated_notice


def render(exercise):
    student = exercise["student"]
    blocks = [f"# {student['title']}"]
    for section in student["sections"]:
        blocks.extend([f"## {section['heading']}", section["text"].rstrip("\r\n")])
    blocks.extend(["## Exercise checkpoint", "\n".join(checkpoint_lines(exercise))])
    return ("\n\n".join(blocks) + "\n").encode("utf-8")


def generate(checkout, check=False, release=None, include=()):
    checkout = checkout.resolve()
    if checkout.is_relative_to(HELPERS.parents[1]):
        lab = checkout.relative_to(HELPERS.parents[1])
    else:
        lab = Path("labs") / checkout.name
    exercises = Path("lab/exercises")
    pages = {}
    for record in load_lab(checkout).values():
        if "student" in record:
            if release is not None and record.get("draft"):
                raise ValueError(f"Cannot release draft exercise {record['id']}")
            path = exercises / f"exercise-{exercise_slug(record)[3:]}" / "README.md"
            source = checkout / path.with_name("exercise.ncl")
            # The schedule supplies IDs, so swapped imports can otherwise write
            # valid instructions beside the wrong exercise files.
            standalone = export_nickel(source, lab_contract(checkout, "spec.ncl"))
            if standalone["student"] != record["student"] or checkpoint_lines(standalone) != checkpoint_lines(record):
                raise ValueError(f"{source} does not match scheduled exercise {record['id']}")
            pages[path] = render(record)

    for spec in (checkout / exercises).glob("*/exercise.ncl"):
        if spec.relative_to(checkout).with_name("README.md") not in pages:
            raise ValueError(f"Unscheduled exercise at {spec}")

    for path, body in pages.items():
        source = lab / path.with_name("exercise.ncl")
        notice = generated_notice("render_lab_readmes.py", str(source))
        content = (notice + "\n\n").encode() + body
        target = checkout / path
        if target.resolve() != target:
            raise ValueError(f"Unexpected symlink at {target}")
        if check or release is not None:
            if not target.is_file() or target.read_bytes() != content:
                raise ValueError(f"Stale {target}. Regenerate with render_lab_readmes.py")
        else:
            target.write_bytes(content)

    if release is None:
        return
    # Never walk the private tree or merge into a previous release.
    for path in include:
        source = checkout / path
        if (path.is_absolute() or ".." in path.parts or ".git" in path.parts
                or path.suffix.lower() == ".ncl" or source.resolve() != source
                or not source.is_file()):
            raise ValueError(f"Expected a regular student file inside the lab: {path}")
    release.mkdir()
    for path in [*pages, *include]:
        target = release / path
        target.parent.mkdir(parents=True, exist_ok=True)
        if path in pages:
            target.write_bytes(pages[path])
        else:
            copy2(checkout / path, target)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="Fail on missing or stale READMEs")
    mode.add_argument("--release", type=Path, help="Check and stage files in a new directory")
    parser.add_argument("--include", type=Path, action="append", default=[],
                        help="Additional reviewed student file relative to checkout (repeatable)")
    args = parser.parse_args()
    if args.include and not args.release:
        parser.error("--include requires --release")
    try:
        generate(**vars(args))
    except (ValueError, OSError) as error:
        parser.error(str(error))
