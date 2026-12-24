"""Read the ordered teaching plans shared by the design reviews."""
from functools import cache
import json
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

HELPERS = Path(__file__).resolve().parent
sys.path.insert(0, str(HELPERS.parents[1]))
from wiki import build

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
        if not re.fullmatch(r"PLAN-[0-9]{2}", folder.name):
            raise ValueError(f"Invalid plan ID {folder.name}")
    design = root.parent
    verify_checkout(design.parent)
    plans = {}
    registry = load_registry(root.parent)
    for week, folder in enumerate(folders, 1):
        ident = folder.name
        if ident != f"PLAN-{week:02}":
            raise ValueError(f"Expected PLAN-{week:02} for week {week}, found {ident}")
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
        prepare_plan(plan, registry)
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


def export_nickel(path, contract=None, *, import_path=None):
    options = ["--apply-contract", contract] if contract else []
    if import_path:
        options.extend(["-I", import_path])
    try:
        result = subprocess.run(["nickel", "export", *options, path],
                                capture_output=True, text=True)
    except FileNotFoundError as error:
        raise ValueError("Install Nickel or enter nix develop to read plans and exercises") from error
    if result.returncode:
        raise ValueError(f"{path}: {result.stderr.strip()}")
    return json.loads(result.stdout)


def export_plan(path):
    """Keep public outcomes and checks exportable without the private checkout."""
    course = path.parents[4]
    labs = course / "labs"
    contract = PLANS / "plan.ncl"
    if labs.exists() and any(labs.iterdir()):
        return export_nickel(path, contract)
    # Nickel resolves imports eagerly. Mirror the relative import in a fallback
    # search directory only for the missing schedule of this week.
    with TemporaryDirectory() as directory:
        root = Path(directory)
        search = root / path.parent.relative_to(course)
        search.mkdir(parents=True)
        stub = root / "labs" / ("lab-" + path.parent.name[-2:]) / "lab/lab.ncl"
        stub.parent.mkdir(parents=True)
        stub.write_text("{}")
        plan = export_nickel(path, contract, import_path=search)
        if plan.get("lab") == {}:
            del plan["lab"]
        return plan


def load_registry(design):
    path = design / "registry.ncl"
    return export_nickel(path if path.is_file() else HELPERS.parent / "registry.ncl")


def localize_outcomes(record, plan_id, field="outcomes"):
    """Strip only the owning plan's prefix, before checking uniqueness and coverage."""
    refs = record.get(field)
    if not distinct(refs):
        raise ValueError(f"Invalid outcome references in {plan_id}/{record.get('id')}")
    local = [ref.removeprefix(plan_id + "/") for ref in refs]
    if not distinct(local) or any(not re.fullmatch(r"OUT-[0-9]{2}", ref) for ref in local):
        raise ValueError(f"Invalid outcome references in {plan_id}/{record.get('id')}: {refs}")
    record[field] = local


def prepare_plan(plan, registry):
    """Validate authored fields and resolve public outcome references before lab assembly."""
    if plan.keys() & {"lab_pin", "exercises", "activities"}:
        raise ValueError("lab_pin, exercises and lab activities are derived fields")
    for entry in scheduled(plan):
        if isinstance(entry, dict) and re.match(r"LAB-[0-9]{2}/", str(entry.get("id", ""))):
            raise ValueError("Qualified exercise IDs are reserved for resolved activities")
    for item in scheduled(plan) + plan.get("checks", []):
        localize_outcomes(item, plan["id"])
    competencies = set(registry["competencies"].values())
    items = competencies.union(registry["concepts"].values(), registry["principles"].values())
    for outcome in plan.get("outcomes", []):
        localize_outcomes(outcome, plan["id"], "requires")
        if "key" in outcome:
            namespace = "plan_" + plan["id"][5:]
            binding = registry["outcomes"].get(namespace, {}).get(outcome["key"])
            if binding != f"{plan['id']}/{outcome['id']}":
                raise ValueError(f"Stale outcome registry for {plan['id']}/{outcome['key']}")
        missing = (set(outcome["targets"]) - competencies) | (set(outcome.get("items", [])) - items)
        if missing:
            raise ValueError(f"{plan['id']}/{outcome['id']}: unknown catalogue references {sorted(missing)}")


def resolve_exercises(plan, design):
    """Build the weekly view from the same validated exercises as the student pages."""
    from labs import index_lab

    exercises = plan["exercises"] = {}
    spec = plan.get("lab", {})
    if "id" not in spec:
        return
    ident = f"LAB-{plan['week']:02}"
    if spec["id"] != ident:
        raise ValueError(f"Expected {ident}, found {spec['id']}")
    course = design.parent
    lab = ident.lower()
    index = index_lab(course / "labs" / lab, spec)
    tasks = []
    plan["lab"] = dict(spec, tasks=tasks, routine=bool(spec["routine_minutes"]))
    plan["software_requirements"] = spec.get("software_requirements", [])
    expanded = []
    for key in spec["exercises"]:
        ref = f"{ident}/{key}"
        record = index[ref]
        directory = f"lab/exercises/exercise-{key[3:]}"
        draft = record.get("draft", False)
        title = record["student"]["title"]
        tasks.append([record["minutes"], title])
        exercises[ref] = dict(record, lab=lab, directory=directory, title=title,
                              implementation="draft" if draft else "implemented")
        if not draft:
            if "lab_pin" not in plan:
                plan["lab_pin"] = lab_pin(course, lab)
            status = check_directory(course, lab, plan["lab_pin"], directory)
            print(f"{ref} {lab}/{directory} — directory {status}", file=sys.stderr)
        for step in record.get("activities", []):
            needs = [f"{ref}/{local}" for local in step.get("requires", [])]
            expanded.append(dict(step, id=f"{ref}/{step['id']}", requires=needs, exercise=ref))
    if expanded:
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
        if not plan.get("title") or not (plan.get("question") or plan.get("problem") or plan.get("check")):
            raise ValueError(f"{key} needs a title and a question, problem or performance check")
        if "check" in plan:
            required = ("notes", "swp", "level", "limit", "check")
            focus = (plan.get("lecture") or plan.get("lab", {})).get("focus")
            if not all(plan.get(k) for k in required) or not focus or not plan.get("lab", {}).get("tasks"):
                raise ValueError(f"{key} needs a complete problem, outcome and check")
        if "level" in plan and plan["level"] not in LEVELS:
            raise ValueError(f"Invalid level for {key}")
        if "notes" in plan and not (CURRICULUM / (plan["notes"] + ".md")).is_file():
            raise ValueError(f"Invalid topic link for {key}")
        readings = plan.get("readings", [])
        if not distinct(readings) or any(ref not in wiki_readings() for ref in readings):
            raise ValueError(f"Invalid wiki readings for {key}: {readings}")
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
                total += session["routine_minutes"]
            if tasks and minutes is not None and total != minutes:
                raise ValueError(f"{key} allocates {total} of {minutes} {kind} minutes")
        if any(field in plan for field in ("outcomes", "activities", "checks")) or lecture.get("activities"):
            validate_schedule(plan)
            for entry in scheduled(plan) + plan["checks"]:
                needs = entry.keys() & {"software_need", "no_software"}
                if ("software" in entry or len(needs) > 1 or ("exercise" in entry and needs) or any(
                        not isinstance(entry[k], str) or not entry[k].strip() for k in needs)):
                    raise ValueError(f"Invalid software need at {entry['id']}")
                if "exercise" in entry and (not isinstance(entry["exercise"], str)
                                            or entry["exercise"] not in plan["exercises"]):
                    raise ValueError(f"Unscheduled exercise at {entry['id']}")
        if "operation_tools" in plan:
            raise ValueError("Declare tools inside each operation")


@cache
def wiki_catalog():
    return build.load(HELPERS.parents[1] / "wiki")


@cache
def wiki_readings():
    catalog = wiki_catalog()
    return {entry["id"]: entry for entry in catalog["topics"] + catalog["examples"]}


def course_terms():
    return wiki_catalog()["course_terms"]


def wiki_term(ref):
    if not isinstance(ref, str) or ref not in course_terms():
        raise ValueError(f"Invalid {str(ref).partition('/')[0]} reference: {ref}")
    return course_terms()[ref]


def wiki_path(ref):
    term = wiki_term(ref)
    return f"../wiki/{term['page']}#{term.get('target', term['key'])}"


def catalogue_title(ref, folder, root=HELPERS.parent):
    if folder == "wiki":
        return f"{ref} · {wiki_term(ref)['title']}"
    prefix = folder.split("/")[-1].upper()
    path = Path(folder) / f"{ref}.md"
    record = root / path
    if not isinstance(ref, str) or not re.fullmatch(rf"{prefix}-[0-9]{{3}}", ref) or not record.is_file():
        raise ValueError(f"Invalid {prefix} reference: {ref}")
    title = next((line[2:] for line in record.read_text().splitlines() if line.startswith("# ")), "")
    if not title.startswith(f"{ref} · "):
        raise ValueError(f"Invalid catalogue heading in {path}")
    return title


ITEM_FOLDERS = {"CONCEPT/": "wiki", "PRIN/": "wiki", "CMP-": "competencies/cmp"}


def item_folder(ref):
    return next((folder for prefix, folder in ITEM_FOLDERS.items() if ref.startswith(prefix)), None)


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
        folder = item_folder(ref)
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
            folder = item_folder(ref)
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


def validate_outcome_links(plan, steps_in_order, *, complete=True):
    """Only a complete schedule can establish activity coverage."""
    key = plan["id"]
    outcomes, checks = plan.get("outcomes", []), plan.get("checks", [])
    ids = set()
    for item in outcomes + steps_in_order + checks:
        if not isinstance(item.get("id"), str) or not item["id"].strip() or item["id"] in ids:
            raise ValueError(f"Missing or duplicate ID: {item.get('id')}")
        ids.add(item["id"])

    known = set()
    for outcome in outcomes:
        if not re.fullmatch(r"OUT-[0-9]{2}", outcome["id"]):
            raise ValueError(f"Invalid outcome ID in {key}: {outcome['id']}")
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
                raise ValueError(f"Invalid outcome references in {key}/{item['id']}: {sorted(refs - known)}")
            covered.update(refs)
        if covered != known and (label == "checks" or complete):
            raise ValueError(f"Missing {label} for {known - covered}")


def validate_schedule(plan):
    key = plan["key"]
    lecture = plan.get("lecture", {})
    lecture_steps = lecture.get("activities", [])
    activities = plan.get("activities", [])
    outcomes, checks = plan.get("outcomes", []), plan.get("checks", [])
    steps_in_order = scheduled(plan)
    if not outcomes or not activities or not checks or not plan.get("lab", {}).get("tasks"):
        raise ValueError(f"Incomplete detailed schedule in {key}")
    validate_outcome_links(plan, steps_in_order)

    earlier = set()
    first = {}
    for position, step in enumerate(steps_in_order):
        in_lecture = position < len(lecture_steps)
        validate_activity(step, in_lecture)
        if in_lecture and "exercise" in step:
            raise ValueError(f"Unscheduled exercise on lecture activity at {step['id']}")
        needs = step.get("requires", [])
        if not in_lecture and needs and any(
                not ref.startswith(f"{step.get('exercise')}/") for ref in needs):
            raise ValueError(f"Expected local prerequisites for {step['id']}")
        if not distinct(needs) or set(needs) - earlier:
            raise ValueError(f"Expected earlier activities for {step['id']}")
        earlier.add(step["id"])
        for ref in step["outcomes"]:
            first.setdefault(ref, position)
    if lecture_steps and sum(a["minutes"] for a in lecture_steps) != lecture.get("minutes"):
        raise ValueError(f"{key} activity minutes disagree with lecture budget")

    steps = {a["id"]: a for a in activities if a.get("actor", "student") == "student"}
    for check in checks:
        if "checkpoint" in check:
            checkpoint = check["checkpoint"]
            step = steps.get(checkpoint) if isinstance(checkpoint, str) else None
            if not step or not set(step["outcomes"]).intersection(check["outcomes"]):
                raise ValueError(f"Invalid eligible checkpoint for {check['id']}")

    if not any("checkpoint" in check for check in checks):
        raise ValueError("Expected an eligible practical checkpoint")
    expected = [ref for ref, record in plan["exercises"].items()
                for _ in record.get("activities", [])]
    if [step.get("exercise") for step in activities] != expected:
        raise ValueError("Invalid exercise order or unscheduled activity")
    for ref, record in plan["exercises"].items():
        total = sum(step["minutes"] for step in activities if step["exercise"] == ref)
        if record.get("activities") and total != record["minutes"]:
            raise ValueError(f"{ref} activity minutes disagree with exercise budget")
    for outcome in outcomes:
        if any(first[p] >= first[outcome["id"]] for p in outcome["requires"]):
            raise ValueError(f"Activity precedes prerequisite for {outcome['id']}")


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
        registry = load_registry(root.parent)
        for path in sorted((root / "plan").glob("PLAN-*/plan.ncl")):
            plan = export_plan(path)
            plan["id"] = path.parent.name
            prepare_plan(plan, registry)
            validate_outcome_links(plan, plan.get("lecture", {}).get("activities", []), complete=False)
        return "Private lab evidence unavailable. Full weekly plans were not checked."
    plans = load_plans(root)
    return f"Validated {len(plans)} weekly plans."


if __name__ == "__main__":
    try:
        print(check_sources())
    except ValueError as error:
        sys.exit(str(error))
