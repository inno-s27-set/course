"""Read the ordered teaching plans shared by the design reviews."""
import json
from pathlib import Path
import re
import subprocess
import sys

HELPERS = Path(__file__).resolve().parent
PLANS = HELPERS.parent / "plans"
CURRICULUM = HELPERS.parent / "curriculum"
ROUTINE = [(15, "the quiz"), (20, "fork and setup"),
           (25, "peer review"), (20, "recovery and debrief")]
LEVELS = {"Remember", "Understand", "Apply", "Analyze", "Evaluate", "Create"}


def load_plans(root=PLANS):
    folders = sorted(path for path in (root / "plan").iterdir() if path.is_dir()
                     and (path.name.startswith("PLAN-") or (path / "plan.ncl").is_file()))
    if not folders:
        raise ValueError("Expected at least one weekly plan")
    for folder in folders:
        if not re.fullmatch(r"PLAN-[0-9]{3}", folder.name):
            raise ValueError(f"Invalid plan ID {folder.name}")
    design = root.parent
    verify_checkout(design.parent)
    plans = {}
    for week, folder in enumerate(folders, 1):
        ident = folder.name
        if ident != f"PLAN-{week:03}":
            raise ValueError(f"Expected PLAN-{week:03} for week {week}, found {ident}")
        path = folder / "plan.ncl"
        if not path.is_file():
            raise ValueError(f"Missing {ident}/plan.ncl")
        plan = export_nickel(path, PLANS / "plan.ncl")
        expected_quiz = f"QUIZ-{week:02}" if 2 <= week <= 10 else None
        if plan.get("quiz") != expected_quiz:
            raise ValueError(f"{ident} expects {expected_quiz or 'no quiz'}")
        key = plan.setdefault("key", ident)
        if key in plans:
            raise ValueError(f"Duplicate plan key {key}")
        plan["id"] = ident
        plan["week"] = week
        plan.setdefault("status", "draft")
        plan.setdefault("requires", [])
        resolve_exercises(plan, design)
        plans[key] = plan
    validate(plans)
    return plans


def git_output(folder, *args):
    result = subprocess.run(["git", "-C", folder, *args], capture_output=True, text=True)
    return result.stdout.strip() if not result.returncode else ""


def lab_pin(course, lab):
    """Use the index so a staged lab update is checked before the course commit."""
    if not (course / ".git").exists():
        return None
    entry = git_output(course, "ls-files", "--stage", "--", "labs")
    if not entry.startswith("160000 ") or not entry.endswith("\tlabs"):
        raise ValueError(f"Missing submodule pin for {lab}")
    return entry.split()[1]


def check_directory(course, lab, pin, directory):
    """Inspect the pinned tree, never a different revision or untracked files."""
    checkout = course / "labs"
    if not pin or not (checkout / ".git").exists():
        return "unchecked"
    if git_output(checkout, "cat-file", "-t", pin) != "commit":
        raise ValueError(f"Missing labs commit {pin}")
    if git_output(checkout, "cat-file", "-t", f"{pin}:{lab}/{directory}") != "tree":
        raise ValueError(f"Missing directory in {lab} at {pin}: {directory}")
    return "verified"


def export_nickel(path, contract=None):
    options = ["--apply-contract", contract] if contract else []
    try:
        result = subprocess.run(["nickel", "export", *options, path],
                                capture_output=True, text=True)
    except FileNotFoundError as error:
        raise ValueError("Install Nickel or enter nix develop to read plans and exercises") from error
    if result.returncode:
        raise ValueError(f"{path}: {result.stderr.strip()}")
    return json.loads(result.stdout)


def scheduled_record(course, lab, entry):
    """Read a lab exercise or the shared investigation behind a draft group."""
    root = course / "labs" / lab / "lab"
    if "group" in entry:
        key = entry["group"]
        if key != f"investigation-{entry.get('investigation')}" or "exercise" in entry:
            raise ValueError(f"Invalid investigation group {key}")
        record = export_nickel(root / "investigation.ncl", HELPERS.parent / "labs/investigation.ncl")
        record["implementation"] = "draft"
    else:
        key = entry["exercise"]
        if not isinstance(key, str) or not re.fullmatch(r"EX-[0-9]{2}", key):
            raise ValueError(f"Invalid lab exercise ID {key}")
        directory = f"lab/exercises/exercise-{key[3:]}"
        path = root.parent / directory / "exercise.ncl"
        record = export_nickel(path, HELPERS.parent / "labs/exercise.ncl")
        if record["id"] != key:
            raise ValueError(f"{path}: expected {key}, found {record['id']}")
        record.update(title=record["student"]["title"], implementation="implemented",
                      directory=directory)
    ref = f"{lab.upper()}/{key}"
    record["lab"] = lab
    earlier = entry.get("outcome_requires", [])
    if not distinct(earlier):
        raise ValueError(f"Invalid outcome prerequisites for {ref}")
    for outcome in record["outcomes"]:
        if not outcome["requires"]:
            outcome["requires"] = earlier
    return ref, record


def resolve_exercises(plan, design):
    """Expand schedule entries once, before the shared validation and report pipeline."""
    week = plan["week"]
    entries = plan.get("activities", [])
    if not isinstance(entries, list) or any(not isinstance(e, dict) for e in entries):
        raise ValueError(f"Invalid activities in {plan['key']}")
    if "lab_pin" in plan or "exercises" in plan:
        raise ValueError("lab_pin and exercises are derived fields")
    for entry in scheduled(plan):
        if isinstance(entry, dict) and re.match(r"LAB-[0-9]{2}/", str(entry.get("id", ""))):
            raise ValueError("Qualified exercise IDs are reserved for resolved activities")
    if not distinct(plan.get("software_requirements", [])):
        raise ValueError(f"Invalid software requirements in {plan['key']}")
    lab = f"lab-{week:02}"
    course = design.parent
    exercises = plan["exercises"] = {}
    expanded = []
    for entry in entries:
        if "exercise" not in entry and "group" not in entry:
            expanded.append(entry)
            continue
        if entry.keys() - {"exercise", "group", "investigation", "minutes", "requires", "outcome_requires"}:
            raise ValueError("Inline activity or unexpected schedule field")
        ref, record = scheduled_record(course, lab, entry)
        if ref in exercises:
            raise ValueError(f"Repeated exercise {ref}")
        exercises[ref] = record
        if record["implementation"] == "implemented":
            if "lab_pin" not in plan:
                plan["lab_pin"] = lab_pin(course, lab)
            pin = plan["lab_pin"]
            status = check_directory(course, lab, pin, record["directory"])
            print(f"{ref} {lab}/{record['directory']} — directory {status}", file=sys.stderr)
        if record.get("outcomes"):
            plan.setdefault("outcomes", []).extend(record["outcomes"])
        requires = entry.get("requires", [])
        if not distinct(requires):
            raise ValueError(f"Invalid prerequisites for {ref}")
        total = 0
        for i, local in enumerate(record.get("activities", [])):
            ident = local.get("id")
            if not isinstance(ident, str) or not re.fullmatch(r"[a-zA-Z0-9_-]+", ident):
                raise ValueError(f"Invalid local activity ID in {ref}")
            if local.keys() & {"investigation", "exercise", "software", "software_need", "no_software"}:
                raise ValueError(f"Unexpected scheduling or software field in {ref}/{ident}")
            if not distinct(local.get("requires", [])):
                raise ValueError(f"Invalid prerequisites for {ref}/{ident}")
            needs = [f"{ref}/{key}" for key in local.get("requires", [])]
            if i == 0:
                needs.extend(f"{lab.upper()}/{key}" if key.startswith("EX-") else key
                             for key in requires)
            if type(local.get("minutes")) is not int or local["minutes"] <= 0:
                raise ValueError(f"Invalid duration in {ref}/{ident}")
            total += local["minutes"]
            expanded.append(dict(local, id=f"{ref}/{ident}", requires=needs, exercise=ref,
                                 investigation=entry.get("investigation")))
        if not total or type(entry.get("minutes")) is not int or entry["minutes"] != total:
            raise ValueError(f"{ref} activity minutes {total} disagree with exercise budget")
    if exercises:
        plan["activities"] = expanded


def validate(plans):
    seen = set()
    for key, plan in plans.items():
        lecture = plan.get("lecture", {})
        for group, field in ((lecture, "activities"), (plan, "activities"),
                             (plan, "outcomes"), (plan, "checks")):
            records = group.get(field, [])
            if not isinstance(records, list) or any(not isinstance(r, dict) for r in records):
                raise ValueError(f"Invalid {field} in {key}")
        validate_tool_list(plan, "staff_tools")
        for field in ("mentioned_tools", "demonstrated_tools"):
            validate_tool_list(lecture, field)
        for check in plan.get("checks", []):
            validate_tool_list(check, "tested_tools")
        for entry in (plan, *scheduled(plan), *plan.get("checks", [])):
            if entry.keys() & {"variant", "variants", "software_variant"}:
                raise ValueError(f"{key} cannot specify a weekly software variant")
        missing = set(plan["requires"]) - seen
        if missing:
            raise ValueError(f"{key} needs earlier plans for {sorted(missing)}")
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
        if any(field in plan for field in ("outcomes", "activities", "checks")) or lecture.get("activities"):
            validate_schedule(plan)
            for entry in scheduled(plan) + plan["checks"]:
                needs = entry.keys() & {"software_need", "no_software"}
                if ("software" in entry or len(needs) > 1 or any(
                        not isinstance(entry[k], str) or not entry[k].strip() for k in needs)):
                    raise ValueError(f"Invalid software need at {entry['id']}")
                if "exercise" in entry and (not isinstance(entry["exercise"], str)
                                            or entry["exercise"] not in plan["exercises"]):
                    raise ValueError(f"Unscheduled exercise at {entry['id']}")
        if "operation_tools" in plan:
            raise ValueError("Declare tools inside each operation")


def catalogue_title(ref, folder, root=HELPERS.parent):
    prefix = folder.split("/")[-1].upper()
    path = Path(folder) / f"{ref}.md"
    record = root / path
    if not isinstance(ref, str) or not re.fullmatch(rf"{prefix}-[0-9]{{3}}", ref) or not record.is_file():
        raise ValueError(f"Invalid {prefix} reference: {ref}")
    title = next((line[2:] for line in record.read_text().splitlines() if line.startswith("# ")), "")
    if not title.startswith(f"{ref} · "):
        raise ValueError(f"Invalid catalogue heading in {path}")
    return title


ITEM_FOLDERS = {"CONCEPT": "concepts/concept", "PRIN": "principles/prin", "CMP": "competencies/cmp"}


ACTIVITY_ROLES = {
    "introduce": ("Exposure", "introduce", ""),
    "assume": ("Assumed prerequisite", "assume", ""),
    "guided": ("Guided practice", "practice", "guided"),
    "independent": ("Independent practice", "practice", "independent"),
    "practise": ("Practice (guidance unknown)", "practice", "guidance unknown"),
}


def activity_operations(step):
    return step.get("operations", [])


def scheduled(plan):
    return plan.get("lecture", {}).get("activities", []) + plan.get("activities", [])


def distinct(values):
    return (isinstance(values, list) and all(isinstance(v, str) and v.strip() for v in values)
            and len(values) == len(set(values)))


def validate_tool_list(record, field):
    refs = record.get(field, [])
    if not distinct(refs):
        raise ValueError(f"Invalid {field}: {refs}")
    for ref in refs:
        catalogue_title(ref, "tools/tool")


def operation_learning(op):
    """Keep assumed knowledge separate from the guidance for performing the action."""
    for field, role in (("requires", "assume"), ("introduces", "introduce"),
                        ("practises", op["role"])):
        for ref in op.get(field, []):
            yield ref, role


def entry_requirements(activities):
    """Find prior learning needed before an ordered activity or exercise begins."""
    needed, prepared = set(), set()
    for activity in activities:
        teaching = activity.get("teaching", {})
        needed.update(ref for ref, role in teaching.items() if role == "assume" and ref not in prepared)
        for op in activity_operations(activity):
            needed.update(set(op.get("requires", [])) - prepared)
            prepared.update(op.get("introduces", []))
            prepared.update(op.get("practises", []))
        # A whole-activity link has no position within its sequence.
        prepared.update(ref for ref, role in teaching.items() if role != "assume")
    return sorted(needed)


def validate_operation(op, actor, location):
    learning = ("requires", "introduces", "practises")
    if (not isinstance(op, dict) or op.keys() - {"action", "result", "role", "tools", *learning}
            or any(not isinstance(op.get(k), str) or not op[k].strip() or "\n" in op[k]
                   for k in ("action", "result"))):
        raise ValueError(f"Invalid operation at {location}")
    role = op.get("role")
    if (not isinstance(role, str) or role not in ACTIVITY_ROLES
            or actor == "staff" and role not in ("introduce", "assume")
            or role in ("introduce", "assume") and op.get("practises")):
        raise ValueError(f"Invalid operation role at {location}")
    validate_tool_list(op, "tools")
    if any(not distinct(op.get(field, [])) for field in learning):
        raise ValueError(f"Invalid learning references at {location}")
    seen = set()
    for ref, _ in operation_learning(op):
        folder = ITEM_FOLDERS.get(ref.partition("-")[0])
        if not folder or ref in seen:
            raise ValueError(f"Invalid or conflicting learning item {ref} at {location}")
        catalogue_title(ref, folder)
        seen.add(ref)


def validate_activity(step, lecture):
    ident = step["id"]
    actor = step.get("actor", None if lecture else "student")
    if actor not in ("staff", "student"):
        raise ValueError(f"Invalid actor at {ident}")
    if type(step.get("minutes")) is not int or step["minutes"] <= 0:
        raise ValueError(f"Invalid duration at {ident}")
    for field in ("task", "support"):
        if not isinstance(step.get(field), str) or not step[field].strip():
            raise ValueError(f"Missing {field} at {ident}")
    for field in ("decisions", "supplied", "results"):
        if field in step and not distinct(step[field]):
            raise ValueError(f"Invalid {field} at {ident}")
    if actor == "staff" and step.get("decisions"):
        raise ValueError(f"Student decisions during demonstration at {ident}")
    if "teaching" in step:
        teaching = step["teaching"]
        if not isinstance(teaching, dict):
            raise ValueError(f"Invalid teaching mapping for {ident}")
        for ref, role in teaching.items():
            folder = ITEM_FOLDERS.get(ref.partition("-")[0])
            if not folder:
                raise ValueError(f"Invalid teaching item: {ref}")
            catalogue_title(ref, folder)
            if (not isinstance(role, str) or role not in ACTIVITY_ROLES
                    or actor == "staff" and role not in ("introduce", "assume")):
                raise ValueError(f"Invalid teaching role at {ident}: {role}")
    ops = activity_operations(step)
    if not isinstance(ops, list) or not ops or {"no_operation", "operation_tools"} & step.keys():
        raise ValueError(f"Invalid operation mapping for {ident}")
    for number, op in enumerate(ops, 1):
        validate_operation(op, actor, f"{ident}/{number}")


def validate_schedule(plan):
    key = plan["key"]
    lecture = plan.get("lecture", {})
    lecture_steps = lecture.get("activities", [])
    activities = plan.get("activities", [])
    outcomes, checks = plan.get("outcomes", []), plan.get("checks", [])
    steps_in_order = scheduled(plan)
    if not outcomes or not activities or not checks or not plan.get("lab", {}).get("tasks"):
        raise ValueError(f"Incomplete detailed schedule in {key}")
    ids = set()
    for item in outcomes + steps_in_order + checks:
        if not isinstance(item.get("id"), str) or not item["id"].strip() or item["id"] in ids:
            raise ValueError(f"Missing or duplicate ID: {item.get('id')}")
        ids.add(item["id"])

    known = set()
    for outcome in outcomes:
        if not distinct(outcome.get("requires")):
            raise ValueError(f"Invalid prerequisites for {outcome['id']}")
        missing = set(outcome["requires"]) - known
        if missing or outcome.get("level") not in LEVELS:
            raise ValueError(f"Invalid level or prerequisite for {outcome['id']}: {missing}")
        known.add(outcome["id"])
    for label, records in (("activities", steps_in_order), ("checks", checks)):
        covered = set()
        for item in records:
            if not distinct(item.get("outcomes")):
                raise ValueError(f"Invalid outcome references in {item['id']}")
            refs = set(item["outcomes"])
            if not refs or refs - known:
                raise ValueError(f"Invalid outcome references in {item['id']}")
            covered.update(refs)
        if covered != known:
            raise ValueError(f"Missing {label} for {known - covered}")

    earlier = set()
    first = {}
    for position, step in enumerate(steps_in_order):
        in_lecture = position < len(lecture_steps)
        validate_activity(step, in_lecture)
        if in_lecture and "investigation" in step:
            raise ValueError(f"Lecture activity in lab at {step['id']}")
        needs = step.get("requires", [])
        if not distinct(needs) or set(needs) - earlier:
            raise ValueError(f"Expected earlier activities for {step['id']}")
        earlier.add(step["id"])
        for ref in step["outcomes"]:
            first.setdefault(ref, position)
    if lecture_steps and sum(a["minutes"] for a in lecture_steps) != lecture.get("minutes"):
        raise ValueError(f"{key} activity minutes disagree with lecture budget")

    steps = {a["id"]: a for a in activities if a.get("actor", "student") == "student"}
    eligible = set()
    for check in checks:
        if "checkpoint" in check:
            checkpoint = check["checkpoint"]
            step = steps.get(checkpoint) if isinstance(checkpoint, str) else None
            if not step or not set(step["outcomes"]).intersection(check["outcomes"]):
                raise ValueError(f"Invalid eligible checkpoint for {check['id']}")
            eligible.add(step["id"])

    totals = [0] * len(plan["lab"]["tasks"])
    for step in activities:
        n = step.get("investigation")
        if type(n) is not int or not 1 <= n <= len(totals) or any(totals[n:]):
            raise ValueError(f"Invalid investigation order at {step['id']}")
        totals[n - 1] += step["minutes"]
    for outcome in outcomes:
        if any(first[p] >= first[outcome["id"]] for p in outcome["requires"]):
            raise ValueError(f"Activity precedes prerequisite for {outcome['id']}")
    if {steps[ident]["investigation"] for ident in eligible} != set(range(1, len(totals) + 1)):
        raise ValueError("Each investigation needs an eligible practical checkpoint")
    if totals != [m for m, _ in plan["lab"]["tasks"]]:
        raise ValueError(f"{key} activity minutes {totals} disagree with lab tasks")


def verify_checkout(course):
    """Check the same lab inputs for validation and every weekly renderer."""
    labs = course / "labs"
    if not labs.exists() or not any(labs.iterdir()):
        return
    pin = lab_pin(course, "labs")
    if pin:
        if not (labs / ".git").exists() or git_output(labs, "rev-parse", "HEAD") != pin:
            raise ValueError(f"Expected labs checkout at {pin}")
        changes = subprocess.check_output(
            ["git", "-C", labs, "status", "--porcelain", "--untracked-files=all", "--", "*.ncl"],
            text=True)
        if changes:
            raise ValueError(f"Lab Nickel sources differ from {pin}:\n{changes}")


def check_sources(root=PLANS):
    """Check public sessions even when the private schedules cannot be evaluated."""
    course = root.parents[1]
    for source in sorted((course / "lectures").glob("lecture-*/session.ncl")):
        session = export_nickel(source)
        if type(session.get("minutes")) is not int or session["minutes"] <= 0:
            raise ValueError(f"{source}: invalid lecture budget")
        if not isinstance(session.get("focus"), str) or not session["focus"].strip():
            raise ValueError(f"{source}: missing lecture focus")
        if "activities" not in session:
            continue
        earlier = set()
        for step in session["activities"]:
            validate_activity(step, True)
            if step["id"] in earlier or set(step.get("requires", [])) - earlier:
                raise ValueError(f"{source}: invalid activity order at {step['id']}")
            earlier.add(step["id"])
        if sum(step["minutes"] for step in session["activities"]) != session["minutes"]:
            raise ValueError(f"{source}: activity minutes disagree with lecture budget")

    labs = course / "labs"
    if not labs.exists() or not any(labs.iterdir()):
        return "Private lab evidence unavailable. Full weekly plans were not checked."
    plans = load_plans(root)
    return f"Validated {len(plans)} weekly plans."


if __name__ == "__main__":
    try:
        print(check_sources())
    except ValueError as error:
        sys.exit(str(error))
