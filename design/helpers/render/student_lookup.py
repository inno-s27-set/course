"""Connect public wiki entries to planned teaching and student tool use."""
from collections import defaultdict

from plans import HELPERS, generated_notice, heading_anchor, scheduled, tool_claims


def wiki_link(title, page, anchor=""):
    path = HELPERS.parents[1] / "wiki" / page
    if not path.is_file():
        return f"{title} (reference unavailable)"
    if anchor:
        text = path.read_text()
        if (f'id="{anchor[1:]}"' not in text and
                not any(heading_anchor(line.lstrip("# ")) == anchor[1:]
                        for line in text.splitlines() if line.startswith("#"))):
            return f"{title} (reference unavailable)"
    return f"[{title}](../../wiki/{page}{anchor})"


def entry_link(entry):
    term = entry["section"]
    return wiki_link(term["title"], entry["page"], "#" + term.get("target", term["key"]))


def week_link(number):
    return f"[Week {number}](weeks.md#week-{number})"


def topic_weeks(events):
    weeks = defaultdict(lambda: defaultdict(set))
    for event in events:
        if event.role in ("introduce", "demonstrate"):
            weeks[event.item][event.week].add("Introduction")
        elif event.role == "practise" and event.at.get("actor") != "staff":
            weeks[event.item][event.week].add("Practice")
    return weeks


def topics(catalogue, events):
    yield "# Where did we cover this topic?"
    yield ("Find a term such as *named volume* and open its definition. Choose a week for the "
           "self-check or open revision for the activity. Wiki entries alone say nothing about "
           "teaching or assessment. Incomplete plans can leave practice unrecorded.")
    yield "Try the [missing vote](../practice.md#where-did-the-vote-go) to test your understanding of storage."
    entries = {e["id"]: e for e in catalogue["entries"]}
    weeks = topic_weeks(events)
    for topic in catalogue["topics"]:
        yield "## " + wiki_link(topic["title"], topic["page"])
        lines = []
        for ref in topic["members"]:
            entry = entries[ref]
            term = entry["section"]
            label = entry_link(entry)
            if term.get("aliases"):
                label += " (" + ", ".join(term["aliases"]) + ")"
            if term["kind"] == "tool":
                label += f" · [Tool use](tools.md#{heading_anchor(term['title'])})"
            parts = [f"{' and '.join(sorted(roles))} in {week_link(n)} · [Revision](../revision.md#week-{n})"
                     for n, roles in sorted(weeks[ref].items())]
            lines.append(f"- {label} — " + (" · ".join(parts) or "Reference only in this guide."))
        yield "\n".join(lines)


def tool_actions(plans):
    """Keep checks out of the public guide. Count each operation once per tool."""
    actions = defaultdict(list)
    for plan in sorted(plans.values(), key=lambda p: p["week"]):
        week = plan["week"]
        lecture = plan.get("lecture", {})
        for ref in lecture.get("demonstrated-tools", []):
            actions[ref].append((week, "Demonstration", "Follow the lecture example."))
        for step in scheduled(plan):
            for op in step.get("operations", []):
                roles = defaultdict(set)
                for claim in tool_claims(op):
                    if claim.tool:
                        roles[claim.tool].add(claim.relationship)
                for ref, relationships in roles.items():
                    if step.get("actor") == "staff":
                        label = "Demonstration"
                    elif "practises" in relationships:
                        label = "Student use"
                    elif "introduces" in relationships:
                        label = "Introduction"
                    else:
                        label = "Prior skill assumed"
                    actions[ref].append((week, label, " ".join(op["action"].split())))
    for uses in actions.values():
        first = None
        for index, (week, label, action) in enumerate(uses):
            if label == "Student use":
                first = first or week
                if week > first:
                    uses[index] = week, "Reuse", action
    return actions


PROCEDURES = {
    "Docker": "Check the running service",
    "Docker Compose": "Keep comparison runs separate",
    "Nix": "Compare command lookup",
    "psql": "Read a stored result",
    "PostgreSQL": "Read a stored result",
}


def tools(catalogue, plans):
    yield "# Where can I practise with this tool?"
    yield ("Open a tool name for the reference. Check Git, Nix and Docker during "
           "[Week 1 setup](../setup.md#before-class). Installation and demonstrations give you "
           "no practice by themselves. Reuse means a planned student attempt in a later week. "
           "Some weeks still have incomplete plans.")
    actions = tool_actions(plans)
    entries = [e for e in catalogue["entries"] if e["section"]["kind"] == "tool"]
    for entry in sorted(entries, key=lambda e: e["section"]["title"].casefold()):
        title = entry["section"]["title"]
        reference = entry_link(entry)
        if reference.startswith("["):
            yield "## " + reference
        else:
            yield "## " + title
            yield "Reference unavailable."
        if title in PROCEDURES:
            procedure = PROCEDURES[title]
            yield wiki_link(procedure, entry["page"], "#" + heading_anchor(procedure))
        lines = []
        uses = actions[entry["id"]]
        for week, label, action in uses:
            lines.append(f"- **{label}** · {week_link(week)} — {action}")
        if not any(label == "Student use" for _, label, _ in uses):
            lines.append("- No student practice recorded.")
        yield "\n".join(lines)


def lookup_pages(evidence, folder):
    notice = generated_notice("render_scope.py", "wiki/wiki.ncl", "design/plans/plan/PLAN-*/plan.ncl")
    footer = "[Topics](topics.md) · [Tools](tools.md) · [Weekly guide](weeks.md) · [Student views](README.md)"
    return {folder / f"{name}.md": "\n\n".join([notice, *sections, footer]) + "\n"
            for name, sections in (("topics", topics(evidence.catalogue, evidence.scheduled.events)),
                                   ("tools", tools(evidence.catalogue, evidence.plans)))}
