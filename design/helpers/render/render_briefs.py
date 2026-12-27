"""Generate instructor implementation briefs from weekly scope and scheduled work."""
if not __package__:
    import _bootstrap

import argparse

from format_views import format_pages
from plans import HELPERS, capability_ref, load_plans, generated_notice

DESIGN = HELPERS.parent


def exercise_requirements(plan):
    """Read each scheduled lab exercise once. Candidate exercises have no effect."""
    activities = {ref: [] for ref in plan["exercises"]}
    for step in plan.get("activities", []):
        if ref := step.get("exercise"):
            activities[ref].append(step["id"])
    requirements = {}
    for ref, ids in activities.items():
        caps = plan["exercises"][ref].get("capabilities", {})
        requirements[ref] = (ids, [capability_ref(ref, key) for key in caps])
    return requirements


def specification_gaps(plan):
    """Structural gaps only. A complete specification makes no claim about a build."""
    gaps = []
    if not plan["exercises"]:
        gaps.append("Schedule the exercises and define their activities.")
    elif not plan.get("activities"):
        gaps.append("Define activities for the scheduled exercises.")
    if plan.get("lecture") and not plan["lecture"].get("activities"):
        gaps.append("Specify the lecture activities and their software needs.")
    if not plan.get("checks"):
        gaps.append("Identify the checks and their evidence.")
    for ref, record in plan["exercises"].items():
        if record["implementation"] == "draft":
            gaps.append(f"{ref} lacks a lab implementation.")
    for label, entry in direct_entries(plan):
        if not entry.get("software-need") and not entry.get("no-software"):
            gaps.append(f"Specify software needs for {label.lower()} {entry['id']}.")
    return gaps


def render(plan):
    lines = [generated_notice("render_briefs.py", f"design/plans/plan/{plan['id']}/plan.ncl"), "",
             f"# Week {plan['week']} · {plan['title']}", "",
             "Instructor implementation brief · [Plan](plan.ncl) · [Instructor overview](README.md)", "",
             "## Scheduled lab exercises", ""]
    if not plan["exercises"]:
        lines.extend(["No exercises scheduled.", ""])
    for ref, record in plan["exercises"].items():
        steps = [a for a in plan.get("activities", []) if a.get("exercise") == ref]
        minutes = record["minutes"]
        lines.extend([f"### {ref}", "", f"{record['title']} · {minutes} min", ""])
        if record["implementation"] == "draft":
            lines.extend(["Draft exercise. No implementation available.", ""])
            if not steps:
                for section in record["student"]["sections"]:
                    text = section["text"].removeprefix("The lab materials are still in preparation.").strip()
                    if text:
                        lab = f"../../../../labs/lab-{plan['week']:02}/lab/"
                        lines.extend([text.replace("](../../setup.md", f"]({lab}setup.md"), ""])
            for section in record.get("instructor", []):
                text = section["text"].replace("](../../../design/", "](../../../")
                lines.extend([f"**{section['heading']}**", "", text, ""])
        else:
            lines.extend([f"Directory in the pinned lab · `{record['lab']}/{record['directory']}`", ""])
        for step in steps:
            lines.append(f"- {step['id']} · {step['minutes']} min — {step['task']}")
        if steps:
            lines.append("")
        lines.extend(["**Required capabilities**", ""])
        for key, value in record.get("capabilities", {}).items():
            lines.append(f"- {capability_ref(ref, key)} — {value}")
        if "capabilities" not in record:
            lines.append("Not specified yet.")
        elif not record["capabilities"]:
            lines.append("None required.")
        lines.append("")
    lines.extend(["## Other requirements", ""])
    lines.extend(f"- {need}" for need in plan.get("software-requirements", []))
    for label, group in direct_entries(plan):
        need = group.get("software-need") or group.get("no-software") or "Software needs unspecified"
        lines.append(f"- {label} · {group['id']} — {need}")
    if lines[-1] == "":
        lines.append("No direct requirements recorded.")
    lines.extend(["", "## Gaps and verification", ""])
    lines.extend(f"- {gap}" for gap in specification_gaps(plan))
    lines.append("- Capability support remains unverified in this brief. Check behavior on the pinned build.")
    return "\n".join(lines) + "\n"


def direct_entries(plan):
    for label, group in (("Lecture", plan.get("lecture", {}).get("activities", [])),
                         ("Lab", plan.get("activities", [])), ("Check", plan.get("checks", []))):
        for entry in group:
            if label == "Lab" and "exercise" in entry:
                continue
            if "checkpoint" in entry and "operations" in entry:
                continue
            yield label, entry


def generate(root=DESIGN, check=False):
    pages = {}
    for plan in load_plans(root / "plans").values():
        path = root / "plans/plan" / plan["id"] / "brief.md"
        pages[path] = render(plan)
    existing = set((root / "plans/plan").glob("PLAN-*/brief.md"))
    stale = existing - pages.keys()
    for path, content in format_pages(pages).items():
        if check:
            if not path.is_file() or path.read_text() != content:
                stale.add(path)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content)
    if stale:
        raise SystemExit("Stale software briefs: " + ", ".join(map(str, sorted(stale))))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail on missing, stale or extra briefs")
    generate(check=parser.parse_args().check)
