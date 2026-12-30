"""Student actions and examples from public catalogue fields and scheduled practice."""
from collections import defaultdict

from plans import KNOWLEDGE_ACTIONS, course_terms, generated_notice, heading_anchor, wiki_term
from render.progression import KNOWLEDGE, term_link
from render.render_competency_records import ordered_indicators


def opportunities(events):
    """Record weeks only. A demonstration, prerequisite or check is never practice."""
    weeks = defaultdict(set)
    for event in events:
        if event.at.get("actor") == "staff" or event.role != "practise":
            continue
        if event.item.startswith(KNOWLEDGE):
            for action in event.actions or ("unspecified",):
                weeks[event.item, action, event.guidance].add(event.week)
        elif event.item.startswith("LVL@"):
            indicator, level = event.item.rsplit("/", 1)
            weeks[indicator, level, event.guidance].add(event.week)
    return weeks


def practice(weeks, item, action):
    parts = []
    for guidance, label in (("guided", "Guided"), ("independent", "Independent"),
                            ("unknown", "Help unspecified")):
        numbers = sorted(weeks.get((item, action, guidance), ()))
        if numbers:
            links = ", ".join(f"[Week {n}](weeks.md#week-{n})" for n in numbers)
            parts.append(f"{label} in {links}")
    return " · ".join(parts)


def skill_examples(ref, indicator, weeks):
    goals = indicator["expectations"]
    target, minimum = goals["target"], goals["minimum"]
    labels = []
    for name, value in (("target", target), ("minimum", minimum)):
        if value == "pending":
            labels.append(f"{name.capitalize()} pending")
        elif value == "no-minimum":
            labels.append("No separate minimum proposed")
        else:
            labels.append(f"Proposed {name} at {value} level")
    yield f"### {indicator['action']}"
    yield " · ".join(labels)
    levels = indicator["levels"]
    matches = {level: practice(weeks, ref, level) for level in levels}
    selected = {level for level in levels if matches[level] or level in (target, minimum)}
    if not selected:
        selected.add("basic")
    for level in ("basic", "intermediate", "advanced"):
        if level in selected:
            detail = levels[level]
            yield (f"**{level.capitalize()}** — {detail['performance']}\n\n"
                   f"**Evidence** — {detail['evidence']}\n\n"
                   f"{matches[level] or 'No practice recorded at this level.'}")


def practice_guide():
    yield ("Guided practice gives you help. Independent practice leaves the decision to you. "
           "A demonstration alone counts as neither. Links show planned opportunities. "
           "Incomplete plans may leave practice unrecorded.")
    yield ("For confirmed requirements, see [assessment and passing SET](../assessment.md) "
           "and [what to show in the investigation](../exam.md#session-10-investigation).")


def skills(records, weeks):
    yield "# What should I be able to do?"
    yield ("Choose a skill and try the action before reading the evidence. "
           "Use the [independent practice cases](../practice.md) to try a changed situation.")
    yield from practice_guide()
    yield ("The target describes a learning goal. A proposed minimum is still under review. "
           "Pending means the level is undecided. When neither a level nor practice is recorded, "
           "the basic example gives you a starting point.")
    yield "\n".join(f"- [{r['title']}](#{heading_anchor(r['title'])})" for r in records.values())
    for owner, record in records.items():
        yield f"## {record['title']}"
        for key, indicator in ordered_indicators(record):
            yield from skill_examples(f"LVL@{owner}//{key}", indicator, weeks)


def knowledge(index, weeks):
    yield "# What should I know?"
    yield ("Try each action separately. Applying a rule with the definition open tells you little "
           "about whether you can recall it later.")
    yield from practice_guide()
    yield ("- **Recognize** — Pick the matching example from several choices.\n"
           "- **Recall** — Close the definition and state the fact or rule from memory.\n"
           "- **Explain** — Give a reason in your own words and connect it to an observation.\n"
           "- **Apply** — Use the idea to predict a result or choose a check in a new case.")
    yield ("For example, identify a named volume in a list of mounts. Then explain why replacing "
           "a container could change which data it sees. Try the [missing vote](../practice.md#where-did-the-vote-go).")
    yield ("Open a term for its wiki definition. Proposed goals await review. "
           "An extra opportunity to practise leaves the learning goal unchanged.")
    terms = (ref for ref in course_terms() if ref.startswith(KNOWLEDGE))
    for ref in sorted(terms, key=lambda item: (wiki_term(item)["title"].casefold(), item)):
        yield f"## {term_link(ref)}"
        entry = index["by-id"].get(ref, {})
        expected = entry.get("expectation", "omitted")
        if isinstance(expected, str):
            yield {"pending": "Learning goal pending.", "omitted": "No learning goal recorded.",
                   "excluded": "Background only."}[expected]
            expected = ()
        lines = []
        for action in (*KNOWLEDGE_ACTIONS, "unspecified"):
            chances = practice(weeks, ref, action)
            if action in expected:
                label = "Proposed goal" if entry.get("proposed") else "Agreed goal"
            elif chances:
                label = "Other practice"
            else:
                continue
            name = "Action unspecified" if action == "unspecified" else action.capitalize()
            lines.append(f"- **{name}** · {label} · {chances or 'No practice recorded.'}")
        yield "\n".join(lines) or "No practice recorded."


def learning_pages(evidence, folder):
    weeks = opportunities(evidence.scheduled.events)
    notice = generated_notice("render_scope.py", "design/competencies/cmp/*.ncl",
                              "design/curriculum/knowledge.ncl", "design/plans/plan/PLAN-*/plan.ncl")
    footer = "[Skills](skills.md) · [Knowledge](knowledge.md) · [Weeks](weeks.md) · [Student views](README.md)"
    pages = {}
    for name, sections in (("skills", skills(evidence.records, weeks)),
                           ("knowledge", knowledge(evidence.knowledge, weeks))):
        pages[folder / f"{name}.md"] = "\n\n".join(
            [notice, *sections, footer]) + "\n"
    return pages
