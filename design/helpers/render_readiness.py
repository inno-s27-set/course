"""Report weekly design coverage and check recorded evidence against its inputs."""
import argparse
from hashlib import sha256
import json
import re
import tomllib

from plans import HELPERS, activity_operations, catalogue_title, load_plans, load_variant, scheduled
from render_briefs import exercise_requirements, specification_gaps, validate_scenario_coverage

DESIGN = HELPERS.parent
LEVELS = ("Outline", "Learning design", "Activity design", "Implementation specification")


def input_revision(plan, variant, requirements, profiles, target, root=DESIGN):
    """Hash authored inputs only. Review records never include their own digest."""
    paths = {f"plans/plan/{plan['id']}/plan.toml"}
    if variant is not None:
        paths.add(f"software-variants/sv/SV-{plan['week']:03}.md")
        paths.update(f"constraints/con/{ref}.md" for ref in variant["constraints"])
    for exercise, (_, caps) in requirements.items():
        paths.add(f"exercises/ex/{exercise}.toml")
        if variant is not None:
            paths.update(f"capabilities/cap/{cap}.md" for cap in caps)
    for outcome in plan.get("outcomes", []):
        for ref in outcome.get("targets", []):
            if isinstance(ref, str) and re.fullmatch(r"CMP-[0-9]{3}", ref):
                paths.add(f"competencies/cmp/{ref}.md")
    digest = sha256(json.dumps([profiles, target], sort_keys=True).encode())
    for path in sorted(paths):
        source = root / path
        content = sha256(source.read_bytes()).digest() if source.is_file() else b"missing"
        digest.update(path.encode() + b"\0" + content)
    return digest.hexdigest()


def design_gaps(plan, variant, requirements, profiles, root=DESIGN):
    outline, learning, activities, software = [], [], [], []
    for field in ("title", "check", "limit", "level"):
        if not plan.get(field):
            outline.append(field)
    if not plan.get("lab", {}).get("tasks"):
        outline.append("lab or defense schedule")
    if plan["key"] != "defense" and not plan.get("lecture", {}).get("minutes"):
        outline.append("lecture budget")

    for group, fields in (("outcomes", ("action", "criterion", "limit", "targets", "rationale")),
                          ("checks", ("outcomes", "evidence", "limit"))):
        if not plan.get(group):
            learning.append(group)
        for entry in plan.get(group, []):
            missing = [field for field in fields if not entry.get(field)]
            if missing:
                learning.append(f"{entry['id']} lacks {', '.join(missing)}")
    for outcome in plan.get("outcomes", []):
        for ref in outcome.get("targets", []):
            try:
                catalogue_title(ref, "competencies/cmp", root)
            except ValueError:
                learning.append(f"Unresolved competency {ref} for {outcome['id']}")
    if profiles.keys() != {check["id"] for check in plan.get("checks", [])}:
        learning.append("Unmatched check classifications in [competencies.toml](../curriculum/competencies.toml)")

    if "staff_tools" not in plan:
        activities.append("staff_tools unknown")
    if plan["key"] != "defense":
        lecture = plan.get("lecture", {})
        for field in ("activities", "mentioned_tools", "demonstrated_tools"):
            if field not in lecture:
                activities.append(f"lecture {field} unknown")
    if not plan.get("activities"):
        activities.append("lab activities unknown")
    for step in scheduled(plan):
        missing = [field for field in ("supplied", "decisions", "results") if field not in step]
        selected = plan.get("operation_tools", {}) | step.get("operation_tools", {})
        missing.extend(f"tool for {op}" for op in activity_operations(step) if op not in selected)
        if missing:
            activities.append(f"{step['id']} lacks {', '.join(missing)}")
    for check in plan.get("checks", []):
        profile = profiles.get(check["id"])
        if profile and profile[1] in ("Sample", "Quiz") and "tested_tools" not in check:
            activities.append(f"{check['id']} tested_tools unknown")

    software.extend(specification_gaps(plan, variant, requirements))
    if variant and variant.get("transitions"):
        validate_scenario_coverage(variant)
        used = {ref for entry in scheduled(plan) + plan.get("checks", []) for ref in entry.get("software", [])}
        unused = variant["transitions"].keys() - used
        if unused:
            software.append("Unscheduled scenarios " + ", ".join(sorted(unused)))
    return [outline, learning, activities, software]


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def evidence(plan, variant, requirements, revision, record):
    """Assess instructor judgment and a timed investigation independently."""
    judgment = record.get("review", {})
    if not judgment:
        review = "Unknown"
    elif judgment.get("revision") != revision:
        review = "Stale"
    elif (all(nonempty(judgment.get(k)) for k in ("reviewer", "decisions", "evidence"))
          and judgment.get("verdict") in ("accepted", "revise")):
        review = judgment["verdict"].title()
    else:
        review = "Incomplete"

    run = record.get("rehearsal", {})
    if not run:
        return review, "Unknown", ["No timed walkthrough recorded."]
    if variant is None:
        implementation = {"status": build_status(plan), "build": plan.get("lab_pin"),
                          "environment": plan["lab"].get("environment")}
    else:
        implementation = variant["implementation"]
    issues = []
    if run.get("revision") != revision:
        issues.append("Stale or missing plan and scope revision.")
    build = implementation.get("build")
    if (implementation["status"] != "available" or not isinstance(build, str)
            or not re.fullmatch(r"[a-f0-9]{40}|[a-f0-9]{64}", build)):
        issues.append("No available build pinned by full commit ID.")
    elif run.get("build") != build:
        issues.append("Stale or missing build.")
    if not nonempty(run.get("observer")):
        issues.append("Missing observer.")
    if not nonempty(run.get("environment")):
        issues.append("Missing environment.")
    elif run["environment"] != implementation.get("environment"):
        issues.append("Stale or unpinned environment.")
    minutes = run.get("minutes")
    budget = sum(m for m, _ in plan.get("lab", {}).get("tasks", []))
    if type(minutes) not in (int, float) or not 0 < minutes <= budget:
        issues.append(f"Require measured time within the {budget}-minute work budget.")
    if run.get("deviations") != []:
        issues.append("Missing deviation review or unresolved deviations.")
    results = run.get("capabilities")
    caps = {cap for _, refs in requirements.values() for cap in refs}
    if not isinstance(results, dict) or results.keys() != caps or any(v != "provided" for v in results.values()):
        issues.append("Missing, extra or unsuccessful capability results.")
    observations = run.get("observations", {})
    if variant is None:
        scenarios = {step["id"]: {"observe": ["result"]} for step in plan.get("activities", [])}
    else:
        scenarios = variant.get("transitions", {})
    if not scenarios or not isinstance(observations, dict) or observations.keys() != scenarios.keys():
        issues.append("Record results for every acceptance scenario.")
    else:
        for ident, scenario in scenarios.items():
            actual = observations[ident]
            if (not isinstance(actual, dict) or actual.keys() != set(scenario["observe"])
                    or not all(nonempty(value) for value in actual.values())):
                issues.append(f"Record each expected observation for {ident}.")
    if run.get("verdict") != "passed":
        issues.append("Missing successful walkthrough verdict.")
    if issues:
        return review, "Stale" if any("Stale" in i for i in issues) else "Incomplete", issues
    return review, f"Passed in {minutes} min", []


def build_status(plan):
    records = plan["exercises"].values()
    if not records:
        return "unverified"
    if any(record["implementation"] == "draft" for record in records):
        return "unavailable"
    return "available" if plan.get("lab_pin") else "unverified"


def render(root=DESIGN):
    data = tomllib.loads((root / "curriculum/competencies.toml").read_text())
    lines = ["# Weekly planning review", "", "<!-- Generated by render_readiness.py. -->", "",
             "The first four columns after the week check authored fields independently. "
             "Instructor review and rehearsal require separate records. No column grants release approval.",
             "See the [review guide](../helpers/README.md#weekly-planning-review) for evidence and revision rules.", "",
             "| Week | " + " | ".join(LEVELS) + " | Instructor review | Rehearsal | Build |",
             "| ---: | --- | --- | --- | --- | --- | --- | --- |"]
    details = []
    for plan in load_plans(root / "plans").values():
        week = plan["week"]
        folder = f"plan/{plan['id']}"
        ref = f"SV-{week:03}"
        variant = None if "exercises" in plan else load_variant(ref, root)
        status = build_status(plan) if variant is None else variant["implementation"]["status"]
        requirements = exercise_requirements(plan, root)
        profiles = data["pilot"] if plan["key"] == "count" else data["checks"].get(plan["key"], {})
        target = data["targets"].get(plan["key"])
        gaps = design_gaps(plan, variant, requirements, profiles, root)
        if not target:
            gaps[1].append("Missing weekly target in [competencies.toml](../curriculum/competencies.toml)")
        revision = input_revision(plan, variant, requirements, profiles, target, root)
        path = root / "plans" / folder / "review.toml"
        record = tomllib.loads(path.read_text()) if path.exists() else {}
        review, rehearsal, issues = evidence(plan, variant, requirements, revision, record)
        if not issues and (any(gaps) or review != "Accepted"):
            rehearsal = "Pending review"
            issues.append("Timed run recorded. Close design gaps and obtain instructor acceptance.")
        fields = ["Gaps" if missing else "Complete" for missing in gaps]
        if variant is None and status == "available":
            status = "pinned"
        lines.append(f"| [{week}](#week-{week}) | " + " | ".join(fields)
                     + f" | {review} | {rehearsal} | {status} |")
        source = f"[Plan]({folder}/plan.toml)"
        scope = f"[Variant](../software-variants/sv/{ref}.md)"
        brief = f"[Brief](../software-variants/briefs/{ref}.md)"
        if variant is None:
            scope = f"[Brief]({folder}/brief.md)"
            brief = "[Exercises](../exercises/README.md)"
        evidence_link = f"[Evidence]({folder}/review.toml)" if path.exists() else "[Evidence guide](../helpers/README.md#weekly-planning-review)"
        details.extend(["", f"## Week {week}", "",
                        f"{source} · {plan['status']} · {scope} · {brief} · {evidence_link}", "",
                        f"Input revision `{revision}`", ""])
        for level, missing in zip(LEVELS, gaps):
            if missing:
                link = scope if level == LEVELS[-1] else source
                details.append(f"- **{level}** · {link}")
                details.extend(f"  - {gap}" for gap in missing)
        if "lecture" not in plan and plan["key"] == "defense":
            details.append("- Lecture · Inapplicable to the defense.")
        lecture = plan.get("lecture", {})
        empty = [key for key in ("mentioned_tools", "demonstrated_tools", "activities") if lecture.get(key) == []]
        if empty:
            details.append("- Lecture · Reviewed absence of " + ", ".join(empty) + ".")
        details.append(f"- **Instructor review** · {review}.")
        details.append(f"- **Rehearsal** · {rehearsal}.")
        details.extend(f"  - {issue}" for issue in issues)
    return "\n".join(lines + details).rstrip() + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    output = DESIGN / "plans/review.md"
    page = render()
    if args.check:
        if not output.is_file() or output.read_text() != page:
            parser.error("Stale plans/review.md. Run render_readiness.py")
    else:
        output.write_text(page)
