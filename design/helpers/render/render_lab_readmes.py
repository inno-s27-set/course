"""Generate and check student and TA lab pages or stage a student release."""
if not __package__:
    import _bootstrap

import argparse
import re
from pathlib import Path
from shutil import copy2

from labs import lab_contract, load_lab
from plans import HELPERS, checkpoint_lines, exercise_slug, export_nickel, generated_notice, numbered_text


def callout(label, text):
    lines = ["> [!NOTE]", f"> **TA · {label}**", ">"]
    lines.extend("> " + line if line else ">" for line in text.splitlines())
    return "\n".join(lines)


def attempt(op, instruction, ta):
    guidance = op.get("guidance", {})
    trouble = op.get("troubleshooting", {})
    if guidance.get("student"):
        yield guidance["student"]
    if ta and guidance.get("instructor"):
        yield callout("Guidance", guidance["instructor"])
    if instruction:
        yield instruction.rstrip("\r\n")
    elif ta:
        yield callout("Possible approach", op["action"])
    if ta:
        yield callout("Expected result", op["result"])
    if trouble.get("student"):
        yield trouble["student"]
    if ta and trouble.get("instructor"):
        yield callout("Troubleshooting", trouble["instructor"])


def checkpoint(exercise, ta):
    questions = exercise.get("checkpoint", {}).get("checks", [])
    if not ta or not questions:
        yield "\n".join(checkpoint_lines(exercise))
        return
    for i, question in enumerate(questions, 1):
        yield numbered_text(i, question["prompt"])
        notes = []
        if "ta-instructions" in question:
            notes.append(question["ta-instructions"])
        notes.append("**Acceptable answer** " + question["expected"])
        method = "\n".join(numbered_text(j, op["action"] + " " + op["result"])
                           for j, op in enumerate(question["operations"], 1))
        if method != f"1. {question['prompt']} {question['expected']}":
            notes.append("**One possible method**\n\n" + method)
        if "hint" in question:
            notes.append("**Hint** " + question["hint"])
        if "follow-ups" in question:
            notes.append("**Optional follow-up questions**\n\n" + "\n".join(
                numbered_text(j, text) for j, text in enumerate(question["follow-ups"], 1)))
        if "limitations" in question:
            notes.append("**Evidence limits** " + question["limitations"])
        yield callout(f"Question {i}", "\n\n".join(notes))


def render(exercise, ta=False):
    student = exercise["student"]
    blocks = [f"# {student['title']}"]
    if ta:
        blocks.append("[Lab guide](../../../TA.md) · [Student instructions](README.md)")
    # Keep unlinked solution steps private and in order. Without an anchor,
    # show them before the next linked attempt or at the end of the exercise.
    operations = [op for step in exercise.get("activities", []) for op in step["operations"]]
    linked = {op["student-section"] for op in operations if "student-section" in op}
    pending = iter(operations)
    for section in student["sections"]:
        heading = section["heading"]
        if heading in linked:
            for op in pending:
                if "student-section" in op:
                    break
                if ta:
                    blocks.extend(attempt(op, None, ta))
            blocks.append(f"## {heading}")
            blocks.extend(attempt(op, section["text"], ta))
        else:
            blocks.extend([f"## {heading}", section["text"].rstrip("\r\n")])
    if ta:
        for op in pending:
            blocks.extend(attempt(op, None, ta))
    blocks.append("## Exercise checkpoint")
    blocks.extend(checkpoint(exercise, ta))
    if exercise.get("autochecker-eligible"):
        blocks.append("Submit your work for this exercise to the autochecker.")
    return ("\n\n".join(blocks) + "\n").encode()


def exercise_dir(record):
    return Path("lab/exercises") / f"exercise-{exercise_slug(record)[3:]}"


def overview(lab, ta):
    info = lab["overview"]
    blocks = [f"# {info['title']}", info["purpose"]]
    if any(ex.get("draft") for ex in lab["exercises"].values()):
        blocks.append("This lab contains draft exercises.\nThe lab materials are still in preparation.")
    if ta:
        timing = f"[Student lab](README.md) · **{lab['minutes']} minutes total**"
        if lab["routine-minutes"]:
            timing += f" including {lab['routine-minutes']} minutes for the shared routine."
        blocks.append(timing)
        blocks.append(callout("Checkpoint selection", 'Ask “What have you done so far?”\n'
                              'For a required check, choose a question from a completed checkpoint '
                              'that demonstrates the skill for this period.\n'
                              'If none is ready, offer guidance, use an earlier lab in the same period or return later.'))
    if "setup" in info:
        blocks.append(info["setup"])
    blocks.append("## Exercises")
    links = []
    for key, ex in lab["exercises"].items():
        directory = exercise_dir(ex)
        link = f"- [{ex['student']['title']}]({directory}/README.md)"
        if ta:
            count = len(ex.get("checkpoint", {}).get("checks", []))
            label = ("Incomplete checkpoint" if not count else
                     f"Checkpoint · {count} question" + ("s" if count > 1 else ""))
            link += (f" · {ex['minutes']} min · [TA guide]({directory}/TA.md)"
                     f" · [{label}]({directory}/TA.md#exercise-checkpoint)")
        if key in info.get("evidence", {}):
            link += " — " + info["evidence"][key]
        links.append(link)
    blocks.append("\n".join(links))
    if "closing" in info:
        blocks.append(info["closing"])
    return ("\n\n".join(blocks) + "\n").encode()


def check_public_page(path, body):
    if re.search(r"\bTA\.md\b|\.ncl\b|> \*\*TA ·".encode(), body, re.I):
        raise ValueError(f"Private file reference or TA callout in {path}")


def generate(checkout, check=False, release=None, include=()):
    checkout = checkout.resolve()
    if checkout.is_relative_to(HELPERS.parents[1]):
        lab = checkout.relative_to(HELPERS.parents[1])
    else:
        lab = Path("labs") / checkout.name
    schedule = next(iter(load_lab(checkout).values()))
    if "overview" not in schedule:
        raise ValueError("Missing lab overview in lab/lab.ncl")
    pages = {Path("README.md"): overview(schedule, False), Path("TA.md"): overview(schedule, True)}
    for record in schedule["exercises"].values():
        if release is not None and record.get("draft"):
            raise ValueError(f"Cannot release draft exercise {record['id']}")
        directory = exercise_dir(record)
        source = checkout / directory / "exercise.ncl"
        # Scheduled IDs alone cannot detect swapped imports.
        standalone = export_nickel(source, lab_contract(checkout, "spec.ncl"))
        for ta, name in ((False, "README.md"), (True, "TA.md")):
            body = render(record, ta)
            if render(standalone, ta) != body:
                raise ValueError(f"{source} does not match scheduled exercise {record['id']}")
            pages[directory / name] = body

    for spec in (checkout / "lab/exercises").glob("*/exercise.ncl"):
        if spec.relative_to(checkout).with_name("README.md") not in pages:
            raise ValueError(f"Unscheduled exercise at {spec}")

    for path, body in pages.items():
        if path.name == "README.md":
            check_public_page(path, body)

    for path, body in pages.items():
        source = lab / (path.with_name("exercise.ncl") if path.parent != Path(".") else "lab/lab.ncl")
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
                or path.name.casefold() == "ta.md" or path.suffix.lower() == ".ncl"
                or source.resolve() != source or not source.is_file()):
            raise ValueError(f"Expected a regular student file inside the lab: {path}")
        if path not in pages and path.suffix.casefold() in {".md", ".markdown"}:
            check_public_page(path, source.read_bytes())
    release.mkdir()
    public = {path: body for path, body in pages.items() if path.name == "README.md"}
    for path in [*public, *include]:
        target = release / path
        target.parent.mkdir(parents=True, exist_ok=True)
        if path in public:
            target.write_bytes(public[path])
        else:
            copy2(checkout / path, target)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="Fail on missing or stale student and TA pages")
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
