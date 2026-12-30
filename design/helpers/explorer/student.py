"""Student-only projection. Never serialize a whole internal evidence record."""
import json
import re
from typing import Literal, TypedDict

from explorer.contract import typescript, unique, validate_type
from plans import HELPERS, heading_anchor
from render.student_learning import opportunities
from render.student_lookup import PROCEDURES, tool_actions, topic_weeks, wiki_link
from render.student_weeks import motivating_problem, outcome, session

TYPES = HELPERS / "explorer/studentDataset.ts"


class StudentWeek(TypedDict):
    id: str
    number: int
    session: str
    problem: str
    goal: str
    exercises: list[str]
    earlier: list[str]
    guide: str
    revision: str


class StudentItem(TypedDict):
    id: str
    kind: Literal["topic", "term", "skill", "tool"]
    title: str
    aliases: list[str]
    members: list[str]
    resource: str
    procedure: str


class Activity(TypedDict):
    week: str
    item: str
    kind: Literal["Introduction", "Practice", "Guided", "Independent", "Help unspecified",
                  "Demonstration", "Student use", "Reuse", "Prior skill assumed"]
    action: str


class StudentDataset(TypedDict):
    version: Literal[1]
    weeks: list[StudentWeek]
    items: list[StudentItem]
    activities: list[Activity]


def types():
    return typescript(StudentDataset, "student.py")


def reference(page, anchor=""):
    if not re.fullmatch(r"(?:[\w-]+/)*[\w-]+\.md", page):
        raise ValueError(f"Unsafe wiki path {page}")
    fragment = f"#{anchor}" if anchor else ""
    if wiki_link("Reference", page, fragment).startswith("["):
        return "../../wiki/" + page + fragment
    return ""


def snapshot(course):
    weeks, items, activities = [], [], []
    plans = course.plans
    ids = {p["week"]: p["id"] for p in plans.values()}
    for plan in sorted(plans.values(), key=lambda p: p["week"]):
        number, ident = plan["week"], plan["id"]
        exercises = [] if plan.get("exam-reference") or plan["key"] == "defense" else [
            ex["title"] for ex in plan.get("exercises", {}).values()]
        weeks.append(dict(id=ident, number=number, session=session(plan)[0],
                          problem=motivating_problem(plan) or "Problem to be confirmed.",
                          goal=outcome(plan), exercises=exercises,
                          earlier=[plans[k]["id"] for k in plan.get("requires", [])],
                          guide=f"weeks.md#week-{number}", revision=f"../revision.md#week-{number}"))

    for topic in course.catalogue["topics"]:
        items.append(dict(id=topic["id"], kind="topic", title=topic["title"], aliases=[],
                          members=topic["members"], resource=reference(topic["page"]), procedure=""))

    events = course.scheduled.events
    teaching = topic_weeks(events)
    tools = tool_actions(plans)
    for entry in course.catalogue["entries"]:
        ref, term, page = entry["id"], entry["section"], entry["page"]
        tool = term["kind"] == "tool"
        procedure = PROCEDURES.get(term["title"]) if tool else None
        items.append(dict(id=ref, kind="tool" if tool else "term", title=term["title"],
                          aliases=term.get("aliases", []), members=[],
                          resource=reference(page, term.get("target", term["key"])),
                          procedure=reference(page, heading_anchor(procedure)) if procedure else ""))
        if tool:
            for week, label, action in tools[ref]:
                activities.append(dict(item=ref, week=ids[week], kind=label, action=action))
        else:
            for week, roles in sorted(teaching[ref].items()):
                for role in sorted(roles):
                    activities.append(dict(item=ref, week=ids[week], kind=role, action=term["title"]))

    practice = opportunities(events)
    for owner, record in sorted(course.records.items()):
        for key, indicator in sorted(record["indicators"].items()):
            ref = indicator["id"]
            items.append(dict(id=ref, kind="skill", title=indicator["action"], aliases=[record["title"]],
                              members=[], resource="skills.md#" + heading_anchor(record["title"]), procedure=""))
            for level, detail in sorted(indicator["levels"].items()):
                for guidance, label in (("guided", "Guided"), ("independent", "Independent"),
                                        ("unknown", "Help unspecified")):
                    for week in sorted(practice.get((f"LVL@{owner}//{key}", level, guidance), ())):
                        activities.append(dict(item=ref, week=ids[week], kind=label,
                                               action=f"{level.capitalize()} · {detail['performance']}"))
    return dict(version=1, weeks=weeks, items=sorted(items, key=lambda item: item["id"]),
                activities=sorted(activities, key=lambda a: (a["week"], a["item"])))


def validate(payload):
    data = json.loads(payload)
    validate_type(data, StudentDataset)
    unique(data["weeks"] + data["items"])
    weeks = {w["id"] for w in data["weeks"]}
    items = {i["id"]: i["kind"] for i in data["items"]}
    for week in data["weeks"]:
        n = week["number"]
        if (n < 1 or week["id"] != f"PLAN-{n:02d}" or week["guide"] != f"weeks.md#week-{n}"
                or week["revision"] != f"../revision.md#week-{n}" or not weeks.issuperset(week["earlier"])):
            raise ValueError("Invalid week or preparation link")
    prefixes = {"topic": "TOPIC:", "skill": "IND@CMP:", "tool": "TOOL@TOPIC:",
                "term": ("CONCEPT@TOPIC:", "PRIN@TOPIC:")}
    for item in data["items"]:
        if (not item["id"].startswith(prefixes[item["kind"]]) or
                not re.fullmatch(r"(?:TOPIC:[\w/-]+|(?:IND@CMP|(?:CONCEPT|PRIN|TOOL)@TOPIC):[\w/-]+//[\w-]+)", item["id"])):
            raise ValueError(f"Invalid identity {item['id']}")
        if item["members"] and (item["kind"] != "topic" or any(
                items.get(ref) not in ("term", "tool") for ref in item["members"])):
            raise ValueError("Invalid topic membership")
        for target in (item["resource"], item["procedure"]):
            if not target:
                continue
            if item["kind"] == "skill" and re.fullmatch(r"skills\.md#[\w-]+", target):
                continue
            if not re.fullmatch(r"\.\./\.\./wiki/(?:[\w-]+/)*[\w-]+\.md(?:#[\w-]+)?", target):
                raise ValueError(f"Unsafe destination {target}")
            page, _, anchor = target.removeprefix("../../wiki/").partition("#")
            if not reference(page, anchor):
                raise ValueError(f"Missing destination {target}")
    for activity in data["activities"]:
        if activity["week"] not in weeks or items.get(activity["item"]) not in ("term", "tool", "skill"):
            raise ValueError("Invalid activity endpoint")
    if re.search(r"://|(?:quiz-bank|private|labs|lectures|design)/|\]\(|[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}", payload):
        raise ValueError("Unexpected link or email in student content")
    return data


def build(course):
    payload = json.dumps(snapshot(course), ensure_ascii=False, separators=(",", ":"), sort_keys=True) + "\n"
    validate(payload)
    return payload
