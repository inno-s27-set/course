"""Public weekly navigation from the same plans as the instructor schedule."""
from plans import wiki_path, wiki_term


def first_case(plan):
    lecture = plan.get("lecture", {})
    lab = plan.get("lab", {})
    owners = [plan, lecture, *lecture.get("activities", []), lab, *plan.get("exercises", {}).values()]
    return next((owner["problem"] for owner in owners if "problem" in owner), {})


def motivating_problem(plan):
    return (plan.get("lecture", {}).get("question") or first_case(plan).get("observed")
            or (plan.get("lab", {}).get("focus") if plan["key"] == "defense" else None))


def outcome(plan):
    scope = plan.get("outcomes", {}).get("expected", {}).get("scope")
    return scope.splitlines()[0] if scope else "Learning goal still to be confirmed."


def references(plan):
    expected = plan.get("outcomes", {}).get("expected", {})
    terms = [item for group in expected.get("knowledge", {}).values() for item in group]
    for item in dict.fromkeys(terms or expected.get("tools", [])):
        yield f"[{wiki_term(item)['title']}](../{wiki_path(item)})"


def session(plan):
    if plan["key"] == "defense":
        return "Live defense", "[Defend your frozen work](exam.md#defend-a-changed-case)"
    parts = ["Lecture"] if "lecture" in plan else []
    if "lab" not in plan:
        return " + ".join([*parts, "lab unconfirmed"]), "To be confirmed"
    if plan.get("exam-reference"):
        return " + ".join([*parts, "individual investigation"]), (
            "[Report and applied repair](exam.md#submit-and-freeze-your-work)")
    return " + ".join([*parts, "lab"]), "[Lab revision and report](submissions.md)"


def schedule_row(plan, plans, last_quiz):
    week = plan["week"]
    problem = motivating_problem(plan) or "Problem to be confirmed"
    kind, work = session(plan)
    prep = ", ".join(f"[Week {plans[key]['week']}](views/weeks.md#week-{plans[key]['week']})"
                     for key in plan.get("requires", [])) or "To be confirmed"
    if plan["key"] == "setup":
        prep = "[Optional setup](setup.md#before-class)"
    quiz = "None" if plan["key"] in ("setup", "defense") else "To be confirmed"
    if plan.get("quiz"):
        label = "Last quiz" if week == last_quiz else "Quiz"
        quiz = f"[{label} on Week {week - 1}](revision.md#week-{week - 1})"
    cells = [f"[Week {week}](views/weeks.md#week-{week})", problem, kind, prep, work, quiz]
    return "| " + " | ".join(" ".join(c.split()).replace("|", "&#124;") for c in cells) + " |"


def catch_up(plan, plans):
    week = plan["week"]
    key = plan["key"]
    yield f"## Week {week}"
    problem = motivating_problem(plan) or "Problem to be confirmed."
    case = first_case(plan)
    if not plan.get("exam-reference") and case.get("context"):
        yield f"{case['context']} {problem}"
    else:
        yield problem
    if key == "setup":
        yield "You can [check your setup](../setup.md#before-class) before class or start in Lab 1."
    elif plan.get("requires"):
        prior = [plans[k] for k in plan["requires"]]
        yield "**Revisit these earlier goals**\n\n" + "\n".join(
            f"- [Week {p['week']}](#week-{p['week']}) — {outcome(p)}" for p in prior)
    else:
        yield "Earlier work to revisit has yet to be confirmed."

    yield f"**Your goal** — {outcome(plan)}"
    if key == "defense":
        yield "Check [when to attend](../exam.md#when-to-attend-the-defense). Keep your submission frozen."
    elif plan.get("exam-reference"):
        yield ("Check [what you can use](../exam.md#what-you-can-use) and "
               "[what to submit](../exam.md#submit-and-freeze-your-work).")
    else:
        exercises = [ex["title"] for ex in plan.get("exercises", {}).values()]
        if exercises:
            yield "**Planned lab**\n\n" + "\n".join(exercises)
        else:
            yield "Lab exercises still to be confirmed."
        yield "No public lab link is listed here. [Find your release](../README.md#find-my-week)."

    if key == "persistence":
        yield ("**Self-check** — Predict what a replacement container will read if it mounts a different "
               "volume at the same path. How would you distinguish a missing vote from a failed read? "
               "Try the [missing vote case](../practice.md#where-did-the-vote-go) and the "
               "[greenhouse investigation](../../wiki/examples/data-loss-after-redeployment.md).")
    elif key == "defense":
        yield ("**Self-check** — [Practise a live defense](../exam.md#defend-a-changed-case). "
               "Change the coupon in the [shipping example](../practice.md#which-shipping-repair-would-you-defend). "
               "Predict each fee aloud and explain how you would check it.")
    elif plan.get("exam-reference"):
        yield ("**Self-check** — [Compare two shipping repairs](../practice.md#which-shipping-repair-would-you-defend). "
               "Predict both results before revealing them and [defend your choice](../exam.md#defend-a-changed-case).")
    else:
        expected = case.get("expected")
        if expected:
            yield (f"**Self-check** — {expected} "
                   "Which observation would show that this holds? Give a case where it would fail.")
        else:
            yield "**Self-check** — Ask which example to try, then predict the result and choose a check."

    links = [*references(plan), f"[Week {week} revision](../revision.md#week-{week})"]
    if any(p["week"] == week + 1 and p.get("quiz") for p in plans.values()):
        links.append(f"[Quiz at the start of session {week + 1}](../quizzes.md#what-to-revise)")
    yield " · ".join(links)


def student_pages(plans, students, header):
    ordered = sorted(plans.values(), key=lambda p: p["week"])
    last_quiz = max((p["week"] for p in ordered if p.get("quiz")), default=None)
    schedule = [header, "", "# Semester roadmap", "",
                "Check SET in Moodle for official dates and deadlines. These sessions are planned.",
                "Choose a week for its exercises and self-check. Review the earlier goals under Prepare.",
                "From the second quiz, include [earlier weeks](quizzes.md#what-to-revise) too.", "",
                "| Week | Problem | Session | Prepare | What to submit or show | At the start of the session |",
                "| --- | --- | --- | --- | --- | --- |",
                *(schedule_row(plan, plans, last_quiz) for plan in ordered), "",
                "[Student views](views/README.md) · [Student handbook](README.md)", ""]
    weeks = [header, "# Prepare or catch up by week",
             "Choose a week in the [roadmap](../schedule.md). These goals describe planned work. "
             "They cannot tell you which actions you already performed independently.",
             "Use Moodle for official dates and [check missed work separately](../faq.md#missed-work)."]
    for plan in ordered:
        weeks.extend(catch_up(plan, plans))
    weeks.append("[Student views](README.md) · [Student handbook](../README.md)")
    return {students / "schedule.md": "\n".join(schedule),
            students / "views/weeks.md": "\n\n".join(weeks) + "\n"}
