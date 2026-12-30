"""Render private quiz specifications from the instructor checkout."""
if not __package__:
    import _bootstrap

import argparse
import sys

from format_views import format_pages
from plans import HELPERS, LEVELS, generated_notice, load_plans
from render.render_competencies import load_competencies


QUIZZES = HELPERS.parents[1] / "assessment/quizzes/quiz"


def render(plan, plans, targets):
    week = plan["week"]
    quiz = plan["quiz"]
    notice = generated_notice("render_quizzes.py", f"assessment/quizzes/quiz/{quiz}.ncl")
    lines = [notice, "", f"# {quiz} · Week {week}", "",
             "Draft coverage · 15 minutes · One point per question", "",
             "| Questions | Taught in | Source competency | Bloom level | Student action |",
             "| --- | --- | --- | --- | --- |"]
    checks = plan["quiz-questions"]
    for i, check in enumerate(checks, 1):
        source = check["week"]
        if not (1 <= source < week) or ((i <= 4 or week == 2) != (source == week - 1)):
            raise ValueError(f"{quiz} question {i} has invalid source week")
        key = plans[source - 1]["key"]
        if check["competency"] not in targets[key]["practice"] or check["level"] not in LEVELS:
            raise ValueError(f"{quiz} question {i} has invalid competency or level")
        lines.append(f"| {i} | Week {source} | {check['competency']} | {check['level']} | {check['prompt']} |")
    lines.extend(["", "## Answer criteria", ""])
    for check in checks:
        lines.extend([f"### {check['id']}", ""])
        for step in check["operations"]:
            lines.append(f"- {step['action']} {step['result']}")
            if step["requires"]:
                lines.append("  - Requires " + ", ".join(step["requires"]))
            if step["assesses"]:
                lines.append("  - Samples " + ", ".join(step["assesses"]))
            else:
                lines.append("  - Review gap — " + step["review-gap"])
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if not QUIZZES.is_dir():
        parser.error("Initialize the private assessment submodule to render quizzes.")
    plans = list(load_plans().values())
    targets = load_competencies()["targets"]
    pages = {
        QUIZZES / (plan["quiz"] + ".md"): render(plan, plans, targets)
        for plan in plans if "quiz" in plan
    }
    for path, content in format_pages(pages).items():
        if args.check:
            if path.read_text() != content:
                sys.exit(f"Regenerate {path.name}")
        else:
            path.write_text(content)


if __name__ == "__main__":
    main()
