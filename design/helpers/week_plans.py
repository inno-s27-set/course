"""Read the ordered teaching plans shared by the design reviews."""
from pathlib import Path
import re
import tomllib

HELPERS = Path(__file__).resolve().parent
WEEKS = HELPERS.parent / "weeks"
CURRICULUM = HELPERS.parent / "curriculum"
ROUTINE = [(15, "the quiz"), (20, "fork and setup"),
           (25, "peer review"), (20, "recovery and debrief")]
LEVELS = {"Remember", "Understand", "Apply", "Analyze", "Evaluate", "Create"}


def load_weeks(root=WEEKS):
    order = tomllib.loads((root / "schedule.toml").read_text())["order"]
    if not isinstance(order, list) or not order:
        raise ValueError("Expected a nonempty schedule")
    weeks = {}
    seen = set()
    for ident in order:
        if not re.fullmatch(r"WEEK-[0-9]{2}", ident):
            raise ValueError(f"Invalid plan ID {ident}")
        if ident in seen:
            raise ValueError(f"Duplicate schedule ID {ident}")
        seen.add(ident)
        path = root / ident / "plan.toml"
        if not path.is_file():
            raise ValueError(f"Unknown schedule ID {ident}")
        plan = tomllib.loads(path.read_text())
        key = plan.setdefault("week", ident)
        if key in weeks:
            raise ValueError(f"Duplicate problem key {key}")
        plan["id"] = ident
        plan.setdefault("status", "draft")
        plan.setdefault("requires", [])
        weeks[key] = plan
    validate(weeks)
    return weeks


def validate(weeks):
    seen = set()
    for key, plan in weeks.items():
        missing = set(plan["requires"]) - seen
        if missing:
            raise ValueError(f"{key} needs earlier weeks for {sorted(missing)}")
        seen.add(key)
        if not plan.get("title") or not (plan.get("problem") or plan.get("check")):
            raise ValueError(f"{key} needs a title and problem or performance check")
        if "check" in plan:
            required = ("notes", "swp", "level", "limit", "check")
            focus = (plan.get("lecture") or plan.get("lab", {})).get("focus")
            if not all(plan.get(k) for k in required) or not focus or not plan.get("lab", {}).get("tasks"):
                raise ValueError(f"{key} needs a complete problem, outcome and check")
        if "level" in plan and plan["level"] not in LEVELS:
            raise ValueError(f"Invalid level for {key}")
        if "notes" in plan and not (CURRICULUM / (plan["notes"] + ".md")).is_file():
            raise ValueError(f"Invalid topic link for {key}")
        for kind in ("lecture", "lab"):
            session = plan.get(kind, {})
            tasks = session.get("tasks", [])
            minutes = session.get("minutes")
            if "check" in plan and kind in plan and minutes is None:
                raise ValueError(f"Missing {kind} budget in {key}")
            if minutes is not None and (type(minutes) is not int or minutes <= 0):
                raise ValueError(f"Invalid {kind} budget in {key}")
            if any(type(m) is not int or m <= 0 or not name for m, name in tasks):
                raise ValueError(f"Invalid {kind} activity in {key}")
            total = sum(m for m, _ in tasks)
            if kind == "lab" and session.get("routine"):
                total += sum(m for m, _ in ROUTINE)
                if len(tasks) not in (2, 3):
                    raise ValueError(f"{key} needs two or three investigations")
            if tasks and minutes is not None and total != minutes:
                raise ValueError(f"{key} allocates {total} of {minutes} {kind} minutes")
