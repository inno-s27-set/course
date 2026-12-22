"""Read the ordered teaching plans shared by the design reviews."""
import json
from pathlib import Path
import re
import subprocess
import sys

import yaml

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
    design = root.parent if (root.parent / "exercises").is_dir() else HELPERS.parent
    plans = {}
    for week, folder in enumerate(folders, 1):
        ident = folder.name
        if ident != f"PLAN-{week:03}":
            raise ValueError(f"Expected PLAN-{week:03} for week {week}, found {ident}")
        path = folder / "plan.ncl"
        if not path.is_file():
            raise ValueError(f"Missing {ident}/plan.ncl")
        plan = export_nickel(path, PLANS / "plan.ncl")
        key = plan.setdefault("key", ident)
        if key in plans:
            raise ValueError(f"Duplicate plan key {key}")
        plan["id"] = ident
        plan["week"] = week
        plan.setdefault("status", "draft")
        plan.setdefault("requires", [])
        resolve_exercises(plan, design)
        plans[key] = plan
    validate(plans, design)
    return plans


def git_output(folder, *args):
    result = subprocess.run(["git", "-C", folder, *args], capture_output=True, text=True)
    return result.stdout.strip() if not result.returncode else ""


def lab_pin(course, lab):
    """Use the index so a staged lab update is checked before the course commit."""
    if not (course / ".git").exists():
        return None
    entry = git_output(course, "ls-files", "--stage", "--", f"labs/{lab}")
    if not entry.startswith("160000 "):
        raise ValueError(f"Missing submodule pin for {lab}")
    return entry.split()[1]


def check_directory(course, lab, pin, directory):
    """Inspect the pinned tree, never a different revision or untracked files."""
    checkout = course / "labs" / lab
    if not pin or not (checkout / ".git").exists() or not git_output(
            checkout, "cat-file", "-t", pin):
        return "unchecked"
    if git_output(checkout, "cat-file", "-t", f"{pin}:{directory}") != "tree":
        raise ValueError(f"Missing directory in {lab} at {pin}: {directory}")
    return "verified"


def export_nickel(path, contract):
    try:
        result = subprocess.run(["nickel", "export", "--apply-contract", contract, path],
                                capture_output=True, text=True)
    except FileNotFoundError as error:
        raise ValueError("Install Nickel or enter nix develop to read plans and exercises") from error
    if result.returncode:
        raise ValueError(f"{path}: {result.stderr.strip()}")
    return json.loads(result.stdout)


def exercise_source(ref, design):
    path = design / f"exercises/ex/{ref}.ncl"
    if not isinstance(ref, str) or not re.fullmatch(r"EX-[0-9]{3}", ref) or not path.is_file():
        raise ValueError(f"Invalid EX reference: {ref}")
    record = export_nickel(path, HELPERS.parent / "exercises/exercise.ncl")
    if "sections" in record:
        record["sections"] = {s["heading"]: s["text"] for s in record["sections"]}
    record["title"] = f"{ref} · {record['title']}"
    return record


def validate_exercise(ref, record):
    if not re.fullmatch(r"lab-[0-9]{2}", str(record.get("lab", ""))):
        raise ValueError(f"Invalid lab for {ref}")
    status = record.get("implementation")
    if status == "implemented":
        path = record.get("directory")
        if not isinstance(path, str) or not all(
                re.fullmatch(r"[a-zA-Z0-9_.-]+", part) and part not in (".", "..")
                for part in path.rstrip("/").split("/")):
            raise ValueError(f"Invalid implementation directory for {ref}")
        record["directory"] = path.rstrip("/")
    elif status != "draft" or "directory" in record:
        raise ValueError(f"Invalid implementation for {ref}")
    capabilities = record.get("capabilities")
    if not isinstance(capabilities, dict) or any(
            not re.fullmatch(r"[a-z0-9_-]+", key) or not isinstance(value, str) or not value.strip()
            for key, value in capabilities.items()):
        raise ValueError(f"Invalid local capabilities in {ref}")
    for field in ("outcomes", "activities"):
        entries = record.get(field, [])
        if not isinstance(entries, list) or any(not isinstance(e, dict) for e in entries):
            raise ValueError(f"Invalid {field} in {ref}")
    return record


def resolve_exercises(plan, design):
    """Expand schedule entries once, before the shared validation and report pipeline."""
    week = plan["week"]
    entries = plan.get("activities", [])
    if not isinstance(entries, list) or any(not isinstance(e, dict) for e in entries):
        raise ValueError(f"Invalid activities in {plan['key']}")
    if "lab_pin" in plan or "exercises" in plan:
        raise ValueError("lab_pin and exercises are derived fields")
    for entry in scheduled(plan):
        if isinstance(entry, dict) and re.match(r"EX-[0-9]{3}/", str(entry.get("id", ""))):
            raise ValueError("Qualified exercise IDs are reserved for resolved activities")
    linked = any("exercise" in e and "id" not in e for e in entries)
    if not linked and "software_requirements" not in plan and (
            design / f"software-variants/sv/SV-{week:03}.md").is_file():
        return  # Legacy inline schedules during migration.
    if not distinct(plan.get("software_requirements", [])):
        raise ValueError(f"Invalid software requirements in {plan['key']}")
    lab = f"lab-{week:02}"
    course = design.parent
    exercises = plan["exercises"] = {}
    expanded = []
    for entry in entries:
        if "exercise" not in entry:
            expanded.append(entry)
            continue
        ref = entry["exercise"]
        if entry.keys() - {"exercise", "investigation", "minutes", "requires"}:
            raise ValueError(f"Inline activity or unexpected field for {ref}")
        record = validate_exercise(ref, exercise_source(ref, design))
        if record.get("lab") != lab:
            raise ValueError(f"{ref} belongs to another lab, expected {lab}")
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
                needs.extend(requires)
            if type(local.get("minutes")) is not int or local["minutes"] <= 0:
                raise ValueError(f"Invalid duration in {ref}/{ident}")
            total += local["minutes"]
            expanded.append(dict(local, id=f"{ref}/{ident}", requires=needs, exercise=ref,
                                 investigation=entry.get("investigation")))
        if not total or type(entry.get("minutes")) is not int or entry["minutes"] != total:
            raise ValueError(f"{ref} activity minutes {total} disagree with exercise budget")
    if linked:
        plan["activities"] = expanded


def validate(plans, design=HELPERS.parent):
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
        for entry in (plan, *scheduled(plan)):
            if "variants" in entry or "variant" in entry:
                raise ValueError(f"{key} inherits its software variant from the week number")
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
            if "exercises" in plan:
                for entry in scheduled(plan) + plan["checks"]:
                    needs = entry.keys() & {"software_need", "no_software"}
                    if ("software" in entry or len(needs) > 1 or any(
                            not isinstance(entry[k], str) or not entry[k].strip() for k in needs)):
                        raise ValueError(f"Invalid software need at {entry['id']}")
                    if "exercise" in entry and (not isinstance(entry["exercise"], str)
                                                or entry["exercise"] not in plan["exercises"]):
                        raise ValueError(f"Unscheduled exercise at {entry['id']}")
            else:
                validate_software(plan, load_variant(f"SV-{plan['week']:03}", design), design)
        elif "operation_tools" in plan:
            validate_tools(plan["operation_tools"], [])


def catalogue_title(ref, folder, root=HELPERS.parent):
    if folder == "exercises/ex":
        return exercise_source(ref, root)["title"]
    prefix = folder.split("/")[-1].upper()
    path = Path(folder) / f"{ref}.md"
    record = root / path
    if not isinstance(ref, str) or not re.fullmatch(rf"{prefix}-[0-9]{{3}}", ref) or not record.is_file():
        raise ValueError(f"Invalid {prefix} reference: {ref}")
    title = next((line[2:] for line in record.read_text().splitlines() if line.startswith("# ")), "")
    if not title.startswith(f"{ref} · "):
        raise ValueError(f"Invalid catalogue heading in {path}")
    return title


ITEM_FOLDERS = {"CONCEPT": "concepts/concept", "PRIN": "principles/prin", "OP": "operations/op"}


ACTIVITY_ROLES = {
    "introduce": ("Exposure", "introduce", ""),
    "assume": ("Assumed prerequisite", "assume", ""),
    "guided": ("Guided practice", "practice", "guided"),
    "independent": ("Independent practice", "practice", "independent"),
    "practise": ("Practice (guidance unknown)", "practice", "guidance unknown"),
}


def activity_operations(step):
    return step.get("operations", [ref for ref in step.get("teaching", {}) if ref.startswith("OP-")])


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


def validate_tools(mapping, operations):
    if not isinstance(mapping, dict) or mapping.keys() - set(operations):
        raise ValueError(f"Unused or invalid operation mappings: {mapping}")
    for op, tool in mapping.items():
        catalogue_title(tool, "tools/tool")
        source = (HELPERS.parent / "operations/op" / f"{op}.md").read_text()
        if tool not in re.findall(r"tools/tool/(TOOL-\d{3})\.md", source):
            raise ValueError(f"Invalid tool for {op}: {tool}")


def validate_activity(step, lecture, exercises=None):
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
    if "exercise" in step and exercises is None:
        catalogue_title(step["exercise"], "exercises/ex")
    if "teaching" in step:
        teaching = step["teaching"]
        if not isinstance(teaching, dict) or not teaching or "operations" in step:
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
    reason = step.get("no_operation")
    if (not distinct(ops) or (ops and "no_operation" in step)
            or (not ops and (not isinstance(reason, str) or not reason.strip()))):
        raise ValueError(f"Invalid operation mapping for {ident}")
    for op in step.get("operations", []):
        catalogue_title(op, "operations/op")
    validate_tools(step.get("operation_tools", {}), ops)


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
        validate_activity(step, in_lecture, plan.get("exercises"))
        if in_lecture and "investigation" in step:
            raise ValueError(f"Lecture activity in lab at {step['id']}")
        needs = step.get("requires", [])
        if not distinct(needs) or set(needs) - earlier:
            raise ValueError(f"Expected earlier activities for {step['id']}")
        earlier.add(step["id"])
        for ref in step["outcomes"]:
            first.setdefault(ref, position)
    validate_tools(plan.get("operation_tools", {}),
                   {op for step in steps_in_order for op in activity_operations(step)})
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


def load_variant(ref, root=HELPERS.parent):
    catalogue_title(ref, "software-variants/sv", root)
    source = (root / "software-variants/sv" / f"{ref}.md").read_text()
    frontmatter = re.match(r"---\n(.*?)^---$", source, re.M | re.S)
    if not frontmatter:
        raise ValueError(f"Expected YAML frontmatter in {ref}")
    try:
        record = yaml.safe_load(frontmatter[1])
    except yaml.YAMLError as error:
        raise ValueError(f"Invalid YAML in {ref}: {error}") from error
    if not isinstance(record, dict) or record.get("status") not in ("draft", "proposed", "accepted"):
        raise ValueError(f"Invalid scope status in {ref}")
    implementation = record.get("implementation")
    if not isinstance(implementation, dict) or implementation.get("status") not in (
            "unverified", "unavailable", "available"):
        raise ValueError(f"Invalid implementation status in {ref}")
    constraints = record.get("constraints")
    if not isinstance(constraints, list):
        raise ValueError(f"Expected a constraints list in {ref}")
    for constraint in constraints:
        catalogue_title(constraint, "constraints/con", root)
    return record


def validate_software(plan, record, root=HELPERS.parent):
    steps = scheduled(plan)
    checks = plan.get("checks", [])
    transitions = record.get("transitions")
    local_data = {"fixtures", "states", "faults", "observations", "capability_observations"}
    if (transitions is None and not local_data.intersection(record)
            and not any("software" in step or "no_software" in step for step in steps + checks)):
        return  # An outline may still lack a software specification.
    if not isinstance(transitions, dict) or not transitions:
        raise ValueError(f"Missing software transitions for {plan['id']}")

    def references(refs, group, owner, allow_empty=False):
        if not distinct(refs) or (not refs and not allow_empty) or set(refs) - set(record[group]):
            raise ValueError(f"Invalid {group} at {owner}")

    for field in ("fixtures", "faults", "observations", "states"):
        entries = record.get(field)
        if not isinstance(entries, dict) or (not entries and field != "faults"):
            raise ValueError(f"Invalid {field} for {plan['id']}")
        for ref, value in entries.items():
            if not isinstance(ref, str) or not ref.strip():
                raise ValueError(f"Invalid ID in {field}")
            if field == "states":
                if not isinstance(value, dict):
                    raise ValueError(f"Invalid state at {ref}")
                references(value.get("faults"), "faults", ref, allow_empty=True)
            elif not isinstance(value, str) or not value.strip():
                raise ValueError(f"Missing {field} detail at {ref}")
    for ref, change in transitions.items():
        if not isinstance(change, dict) or not all(isinstance(change.get(k), str) and change[k].strip()
                                                   for k in ("action", "environment")):
            raise ValueError(f"Invalid transition at {ref}")
        references([change.get("fixture")], "fixtures", ref)
        references([change.get("to")], "states", ref)
        if "from" in change:
            references([change["from"]], "states", ref)
        references(change.get("observe"), "observations", ref)
    mappings = record.get("capability_observations", {})
    if not isinstance(mappings, dict):
        raise ValueError(f"Invalid capability observations for {plan['id']}")
    for cap, refs in mappings.items():
        catalogue_title(cap, "capabilities/cap", root)
        references(refs, "observations", cap)

    for group in (plan.get("lecture", {}).get("activities", []), plan.get("activities", []), checks):
        current = previous = None
        for entry in group:
            ident = entry["id"]
            if "no_software" in entry:
                reason = entry["no_software"]
                if "software" in entry or not isinstance(reason, str) or not reason.strip():
                    raise ValueError(f"Invalid no_software at {ident}")
                continue
            references(entry.get("software"), "transitions", ident)
            if group is checks:
                continue  # Evidence may refer back to any earlier scenario.
            for ref in entry["software"]:
                change = transitions[ref]
                if ref != previous and "from" in change and change["from"] != current:
                    raise ValueError(f"Impossible transition {ref} from {current} at {ident}")
                current, previous = change["to"], ref
