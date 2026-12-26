"""Render private quiz specifications from the instructor checkout."""
if not __package__:
    import _bootstrap

import argparse
import sys

from plans import HELPERS, LEVELS, export_nickel, generated_notice, load_plans
from render.render_competencies import load_competencies


QUIZZES = HELPERS.parents[1] / "assessment/quizzes/quiz"
CONTRACT = HELPERS.parent / "assessment/quiz.ncl"


def render(plan, plans, targets):
    week = plan["week"]
    quiz = plan["quiz"]
    data = export_nickel(QUIZZES / f"{quiz}.ncl", CONTRACT)
    notice = generated_notice("render_quizzes.py", f"assessment/quizzes/quiz/{quiz}.ncl")
    lines = [notice, "", f"# {quiz} · Week {week}", "",
             "Draft coverage · 15 minutes · One point per question", "",
             "| Questions | Taught in | Competency | Bloom level | Student action |",
             "| --- | --- | --- | --- | --- |"]
    checks = data["checks"]
    if len(checks) != 5:
        raise ValueError(f"{quiz} needs five questions")
    for i, check in enumerate(checks, 1):
        source = check["week"]
        if not (1 <= source < week) or ((i <= 4 or week == 2) != (source == week - 1)):
            raise ValueError(f"{quiz} question {i} has invalid source week")
        key = plans[source - 1]["key"]
        if check["competency"] not in targets[key]["practice"] or check["level"] not in LEVELS:
            raise ValueError(f"{quiz} question {i} has invalid competency or level")
        lines.append(f"| {i} | Week {source} | {check['competency']} | {check['level']} | {check['action']} |")
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if not QUIZZES.is_dir():
        parser.error("Initialize the private assessment submodule to render quizzes.")
    plans = list(load_plans().values())
    targets = load_competencies()["targets"]
    for plan in plans:
        if "quiz" in plan:
            path = QUIZZES / (plan["quiz"] + ".md")
            content = render(plan, plans, targets)
            if args.check:
                if path.read_text() != content:
                    sys.exit(f"Regenerate {path.name}")
            else:
                path.write_text(content)


if __name__ == "__main__":
    main()
