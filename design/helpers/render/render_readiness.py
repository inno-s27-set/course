"""Report weekly design coverage and check recorded evidence against its inputs."""
if not __package__:
    import _bootstrap

import argparse
from hashlib import sha256
import json
import re

from format_views import format_pages
from plans import check_tools, check_targets, scheduled_checks, target_parts
from plans import HELPERS, catalogue_title, export_nickel, generated_notice, load_plans
from render.progression import level_events
from render.render_briefs import specification_gaps
from competency_model import load_competencies

DESIGN = HELPERS.parent
LEVELS = ("Outline", "Learning design", "Activity design", "Implementation specification")


def input_revision(plan, profiles, target, root=DESIGN):
    """Hash authored inputs only. Review records never include their own digest."""
    paths = {f"plans/plan/{plan['id']}/plan.ncl"}
    if "quiz" in plan:
        paths.add(f"../assessment/quizzes/quiz/{plan['quiz']}.ncl")
    for name in ("lecture", "session", "coverage"):
        lecture = f"../lectures/lecture-{plan['week']:02}/{name}.ncl"
        if (root / lecture).is_file():
            paths.add(lecture)
    lab = f"../labs/lab-{plan['week']:02}/lab"
    for pattern in ("*.ncl", "exercises/exercise-*/exercise.ncl"):
        for source in (root / lab).glob(pattern):
            paths.add(str(source.relative_to(root)))
    for event in level_events(plan):
        owner, _ = target_parts(event.item)
        paths.add(f"competencies/cmp/{owner.removeprefix('CMP:')}.ncl")
    digest = sha256(json.dumps([profiles, target], sort_keys=True).encode())
    for path in sorted(paths):
        source = root / path
        content = sha256(source.read_bytes()).digest() if source.is_file() else b"missing"
        digest.update(path.encode() + b"\0" + content)
    return digest.hexdigest()


def design_gaps(plan, profiles, root=DESIGN):
    outline, learning, activities = [], [], []
    if not plan.get("outcomes", {}).get("expected", {}).get("scope"):
        outline.append("expected scope")
    if not plan.get("lab", {}).get("tasks"):
        outline.append("lab or defense schedule")
    if plan["key"] != "defense" and not plan.get("lecture", {}).get("minutes"):
        outline.append("lecture budget")

    if not scheduled_checks(plan):
        learning.append("checks")
    for check in scheduled_checks(plan):
        if not check.get("expected"):
            learning.append(f"{check['id']} lacks expected")
        if any("review-gap" in op for op in check["operations"]):
            learning.append(f"{check['id']} target needs review")
        elif check["kind"] != "Quiz" and check_targets(check)[1] is None:
            learning.append(f"{check['id']} assessment levels unresolved")
    events = list(level_events(plan))
    if not any(event.role == "practise" for event in events):
        learning.append("No practice mapped to indicator levels")
    for event in events:
        try:
            catalogue_title(target_parts(event.item)[0], "competencies/cmp", root)
        except ValueError:
            learning.append(f"Unresolved competency {event.item} for {event.source}")
    if profiles.keys() != {check["id"] for check in plan.get("checks", [])}:
        learning.append("Unmatched check classifications in [competencies.ncl](../curriculum/competencies.ncl)")

    for ref, exercise in plan.get("exercises", {}).items():
        if "checkpoint" not in exercise:
            learning.append(f"{ref} incomplete checkpoint")
    if plan["key"] != "defense":
        lecture = plan.get("lecture", {})
        for field in ("activities", "mentioned-tools", "demonstrated-tools"):
            if field not in lecture:
                activities.append(f"lecture {field} unknown")
    if not plan.get("activities"):
        activities.append("lab activities unknown")
    else:
        for ref, exercise in plan["exercises"].items():
            if not exercise.get("activities"):
                activities.append(f"{ref} activities unknown")
    for step in plan.get("lecture", {}).get("activities", []):
        missing = [field for field in ("supplied", "decisions", "results") if field not in step]
        if missing:
            activities.append(f"{step['id']} lacks {', '.join(missing)}")
    for check in scheduled_checks(plan):
        profile = profiles.get(check["id"])
        eligible = profile[1] in ("Sample", "Quiz") if profile else check.get("kind") == "Quiz"
        if eligible and not check_tools(check)[1]:
            activities.append(f"{check['id']} assessed tools unknown")

    return [outline, learning, activities, specification_gaps(plan)]


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def evidence(plan, revision, record):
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
    issues = []
    if run.get("revision") != revision:
        issues.append("Stale or missing plan and scope revision.")
    build = plan.get("lab-pin")
    if (build_status(plan) != "available" or not isinstance(build, str)
            or not re.fullmatch(r"[a-f0-9]{40}|[a-f0-9]{64}", build)):
        issues.append("No available build pinned by full commit ID.")
    elif run.get("build") != build:
        issues.append("Stale or missing build.")
    if not nonempty(run.get("observer")):
        issues.append("Missing observer.")
    if not nonempty(run.get("environment")):
        issues.append("Missing environment.")
    elif not nonempty(record.get("expected-environment")):
        issues.append("Missing expected environment.")
    elif run["environment"] != record["expected-environment"]:
        issues.append("Stale environment. The observed configuration differs from the review target.")
    minutes = run.get("minutes")
    budget = sum(m for m, _ in plan.get("lab", {}).get("tasks", []))
    if type(minutes) not in (int, float) or not 0 < minutes <= budget:
        issues.append(f"Require measured time within the {budget}-minute work budget.")
    if run.get("deviations") != []:
        issues.append("Missing deviation review or unresolved deviations.")
    observations = run.get("observations", {})
    activities = {step["id"] for step in plan.get("activities", [])}
    if not activities or not isinstance(observations, dict) or observations.keys() != activities:
        issues.append("Record results for every lab activity.")
    else:
        for ident, actual in observations.items():
            if (not isinstance(actual, dict) or actual.keys() != {"result"}
                    or not nonempty(actual["result"])):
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
    return "available" if plan.get("lab-pin") else "unverified"


def findings(plan, gaps, review, rehearsal, issues, folder):
    details = []
    for level, missing in zip(LEVELS, gaps):
        if missing:
            link = f"[Brief]({folder}/brief.md)" if level == LEVELS[-1] else f"[Plan]({folder}/plan.ncl)"
            details.append(f"- **{level}** · {link}")
            details.extend(f"  - {gap}" for gap in missing)
    if "lecture" not in plan and plan["key"] == "defense":
        details.append("- Lecture · Inapplicable to the defense.")
    lecture = plan.get("lecture", {})
    empty = [key for key in ("mentioned-tools", "demonstrated-tools", "activities") if lecture.get(key) == []]
    if empty:
        details.append("- Lecture · Reviewed absence of " + ", ".join(empty) + ".")
    details.append(f"- **Instructor review** · {review}.")
    details.append(f"- **Rehearsal** · {rehearsal}.")
    details.extend(f"  - {issue}" for issue in issues)
    return details


def views(root=DESIGN):
    """Calculate each week once for both the original review and instructor view."""
    data = load_competencies(root / "curriculum")
    notice = generated_notice("render_readiness.py",
                              "design/plans/plan/PLAN-*/plan.ncl",
                              "design/plans/plan/PLAN-*/review.ncl",
                              "design/curriculum/competencies.ncl")
    lines = [notice, "", "# Weekly planning review", "",
             "The first four columns after the week check authored fields independently. "
             "Instructor review and rehearsal require separate records. No column grants release approval.",
             "See the [review guide](../helpers/README.md#weekly-planning-review) for evidence and revision rules.", "",
             "| Week | " + " | ".join(LEVELS) + " | Instructor review | Rehearsal | Build |",
             "| ---: | --- | --- | --- | --- | --- | --- | --- |"]
    readiness = [notice, "", "# What remains before we can teach each week?", "",
                 "Open a week for the exact gaps and the input revision to review.",
                 "A pinned build identifies a revision. It does not verify the environment.",
                 "Even complete records never grant release approval.", "",
                 "| Week | Design gaps | Build | Instructor review | Timed walkthrough |",
                 "| ---: | --- | --- | --- | --- |"]
    outstanding, complete = [], []
    weekly, sections = [], []
    for plan in load_plans(root / "plans").values():
        week = plan["week"]
        folder = f"plan/{plan['id']}"
        status = build_status(plan)
        profiles = data["pilot"] if plan["key"] == "count" else data["checks"].get(plan["key"], {})
        target = data["targets"].get(plan["key"])
        gaps = design_gaps(plan, profiles, root)
        if not target:
            gaps[1].append("Missing weekly target in [competencies.ncl](../curriculum/competencies.ncl)")
        revision = input_revision(plan, profiles, target, root)
        path = root / "plans" / folder / "review.ncl"
        record = export_nickel(path) if path.exists() else {}
        review, rehearsal, issues = evidence(plan, revision, record)
        if not issues and (any(gaps) or review != "Accepted"):
            rehearsal = "Pending review"
            issues.append("Timed run recorded. Close design gaps and obtain instructor acceptance.")
        fields = ["Gaps" if missing else "Complete" for missing in gaps]
        if status == "available":
            status = "pinned"
        lines.append(f"| [{week}](#week-{week}) | " + " | ".join(fields)
                     + f" | {review} | {rehearsal} | {status} |")
        missing_levels = [level for level, missing in zip(LEVELS, gaps) if missing]
        rows = outstanding if missing_levels or status != "pinned" or review != "Accepted" or issues else complete
        rows.append(f"| [{week}](#week-{week}) | {', '.join(missing_levels) or 'None'} | "
                    f"{status} | {review} | {rehearsal} |")

        source = f"[Plan]({folder}/plan.ncl)"
        brief = f"[Brief]({folder}/brief.md)"
        exercises = f"[Exercises]({folder}/brief.md#scheduled-lab-exercises)"
        evidence_link = f"[Evidence]({folder}/{path.name})" if path.exists() else "[Evidence guide](../helpers/README.md#weekly-planning-review)"
        weekly.extend(["", f"## Week {week}", "",
                       f"{source} · {plan['status']} · {brief} · {exercises} · {evidence_link}", "",
                       f"Input revision `{revision}`", ""])
        weekly.extend(findings(plan, gaps, review, rehearsal, issues, folder))

        base = f"../plans/{folder}"
        links = (f"[Overview]({base}/README.md) · [Plan]({base}/plan.ncl) · {plan['status']} · "
                 f"[Brief]({base}/brief.md) · [Exercises]({base}/brief.md#scheduled-lab-exercises) · "
                 f"[Evidence]({base}/evidence.md)")
        if path.exists():
            links += f" · [Review record]({base}/review.ncl)"
        procedure = ("[Exam pilot and grading](../checks.md#exam-pilot-and-grading)" if week >= 10
                     else "[Questions for students](../checks.md#questions-for-students)")
        sections.extend(["", f"## Week {week}", "", links, "",
                          f"[Check preparation](../checks.md#check-preparation-before-use) · "
                          f"[Check the build and environment](../checks.md#before-involving-students) · {procedure}", "",
                          " · ".join(f"{level} **{field}**" for level, field in zip(LEVELS, fields)), "",
                          f"- **Build** · {status}."])
        sections.extend(findings(plan, gaps, review, rehearsal, issues, base))
        sections.extend(["", f"Input revision `{revision}`"])
    readiness += [*outstanding, *complete, "",
                  "The table lists unfinished design levels. Weeks with outstanding work come first.",
                  "Unknown means no judgment or timed run was recorded. "
                  "Use the [review guide](../helpers/README.md#record-a-judgment-or-rehearsal) "
                  "to record or repeat a review in `review.ncl`.", "",
                  "## What a walkthrough can establish", "",
                  "A staff walkthrough can expose a shortcut. Its timing cannot establish how long students need.",
                  "Use the [questions for students](../checks.md#questions-for-students) separately. "
                  "A pilot covers a whole activity with representative students under the intended conditions.",
                  "The [Week 7 local trace and replays](../curriculum/week-7.md#what-the-pilot-leaves-open) "
                  "do not cover the proposed staged investigation or the [exam pilot](../checks.md#exam-pilot-and-grading).",
                  "See the [Week 7 rehearsal task](<../../backlog/tasks/task-116 - "
                  "Rehearse-the-Week-7-brief-against-a-pinned-private-build.md>) for its scope.",
                  "Review the [course sequence and software scope](<../../backlog/tasks/task-126 - "
                  "Review-progression-and-software-scope-after-all-eleven-plans-are-detailed.md>) separately."]
    return {root / "plans/review.md": "\n".join(lines + weekly).rstrip() + "\n",
            root / "views/readiness.md": "\n".join(readiness + sections).rstrip() + "\n"}


def render(root=DESIGN):
    return views(root)[root / "plans/review.md"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for output, page in format_pages(views()).items():
        if args.check:
            if not output.is_file() or output.read_text() != page:
                parser.error(f"Stale {output}. Run render_readiness.py")
        else:
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_text(page)
