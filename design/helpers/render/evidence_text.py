"""Format public evidence and preserve tied earliest opportunities."""
from html import escape

from course_coverage import compare


def plain(value):
    if isinstance(value, dict):
        value = value["unresolved"]
    return escape(" ".join(value.split()), quote=False).replace("|", "&#124;").replace("[", "&#91;")


def point(at):
    details = [at["location"], at["anchor"]]
    for key in ("exercise", "activity", "operation", "check", "timing"):
        if key in at and at[key] != at["anchor"]:
            details.append(f"{key} {at[key]}")
    return plain(" · ".join(details))


def first(events):
    """Keep tied or incomparable candidates in the earliest week."""
    if not events:
        return "—"
    week = min(e.week for e in events)
    candidates = [e for e in events if e.week == week]
    count = sum(not any(compare(other.at, e.at) == -1 for other in candidates)
                for e in candidates)
    return f"W{week}" + (f" × {count}" if count > 1 else "")


def describe(event, prefix="", *, labels=False):
    at = event.at
    plan = at["plan"]
    fields = [point(at), event.role, at.get("relationship"), at.get("level")]
    if labels:
        fields.extend([f"performance {event.performance}", f"guidance {event.guidance}"])
    else:
        fields.extend([event.performance, event.guidance])
    if at["location"] != "quiz":
        fields.extend([event.scope, event.support])
    if not labels or event.source != at["anchor"]:
        fields.append(event.source)
    fields.append(event.reason)
    for use in event.occurrences:
        fields.append(" · ".join(filter(None, [use.at["operation"], ", ".join(use.actions)])))
    if event.actions and not event.occurrences:
        fields.append("knowledge " + ", ".join(event.actions))
    if event.changed_case is not None:
        fields.append("changed case" if event.changed_case else "same case")
    if at.get("actor") == "staff":
        fields.append("instructor demonstration")
    elif event.legacy_intro:
        fields.append("form unspecified")

    def format_field(value):
        if value == event.source and value.startswith("external.md#"):
            title = value.split("#", 1)[1].replace("-", " ")
            return f"[{title}]({prefix}{value})"
        return plain(value)

    return (f"[W{event.week}]({prefix}plans/plan/{plan}/README.md) · {fields[0]} · "
            + " · ".join(format_field(s) for s in fields[1:] if s))
