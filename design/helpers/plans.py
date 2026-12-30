"""Read the ordered teaching plans shared by the design reviews."""
import copy
from functools import cache
from typing import NamedTuple
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

from nickel import NickelException, run as nickel_run

HELPERS = Path(__file__).resolve().parent
sys.path.insert(0, str(HELPERS.parents[1]))
from wiki import build
from wiki.build import generated_notice

PLANS = HELPERS.parent / "plans"
CURRICULUM = HELPERS.parent / "curriculum"
ROUTINE = [(15, "the quiz"), (20, "fork and setup"),
           (25, "peer review"), (20, "recovery and debrief")]
LEVELS = {"Remember", "Understand", "Apply", "Analyze", "Evaluate", "Create"}
BOPPPS_PHASES = {"Bridge", "Objective", "Pre-assessment", "Participatory",
                 "Post-assessment", "Summary"}
ANSI_ESCAPE = re.compile(r"\x1b\[[0-9;]*m")
SLUG = re.compile(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*")
SCOPE = r"(?:PLAN-[0-9]{2}|LAB-[0-9]{2}//EX-[0-9]{2})//"
ACTIVITY_ID = re.compile(rf"(?:ACT@{SCOPE})?{SLUG.pattern}")
OPERATION_ID = re.compile(rf"(?:OP@{SCOPE}ACT:{SLUG.pattern}//)?{SLUG.pattern}")


def exercise_ref(lab_id, key):
    return f"EX@{lab_id}//{key}"


def exercise_ends(activities):
    """Map each exercise to the index of its final scheduled activity."""
    return {step["exercise"]: i for i, step in enumerate(activities) if "exercise" in step}


def numbered_text(number, text):
    """Keep continuation lines and paragraphs inside the Markdown list item."""
    prefix = f"{number}. "
    lines = text.splitlines()
    return "\n".join([prefix + lines[0], *(" " * len(prefix) + line if line else "" for line in lines[1:])])


def check_format(check):
    return {"OralExplanation": "Oral explanation", "WrittenResponse": "Written response",
            "ArtifactInspection": "Artifact inspection"}.get(check["kind"], check["kind"])


def knowledge_objectives(operation):
    annotations = knowledge_actions(operation)
    for item in operation.get("assesses", annotations):
        if item in annotations:
            yield f"{item} ({', '.join(annotations[item])})"
        elif not item.startswith("LVL@"):
            yield item


def checkpoint_lines(exercise):
    questions = exercise.get("checkpoint", {}).get("checks", [])
    if not questions:
        return ["Incomplete checkpoint.", "This draft has no questions yet."]
    return ["**Check your understanding**", "", "A TA may ask any of these questions.", "",
            *(numbered_text(i, q["prompt"]) for i, q in enumerate(questions, 1))]


def activity_ref(exercise, activity):
    """Qualify a local lab activity under its EX@ exercise reference."""
    if not exercise.startswith("EX@"):
        raise ValueError(f"Invalid exercise reference: {exercise}")
    return f"ACT@{exercise[3:]}//{activity}"


def lecture_activity_ref(plan_id, activity):
    return f"ACT@{plan_id}//{activity}"


def exercise_slug(exercise):
    """Local key of an exercise: its `key`, else the last segment of its `id`."""
    if not isinstance(exercise, dict):
        return exercise
    if exercise.get("key"):
        return exercise["key"]
    ident = exercise.get("id", "")
    return ident.split("//")[-1] if isinstance(ident, str) else ident


def validate_exercise(record):
    ident = record.get("id") if isinstance(record, dict) else None
    slug = ident.split("//")[-1] if isinstance(ident, str) else ""
    if not slug or record.get("key", slug) != slug:
        raise ValueError(f"Invalid exercise key at {ident}")


def activity_slug(step):
    """Local key of an activity: its `key`, else the last segment of its `id`."""
    if not isinstance(step, dict):
        return step
    if step.get("key"):
        return step["key"]
    ident = step.get("id", "")
    return ident.split("//")[-1] if isinstance(ident, str) else ident


def operation_slug(operation):
    """Local key of an operation: its `key`, else the last segment of its `id`."""
    if not isinstance(operation, dict):
        return operation
    if operation.get("key"):
        return operation["key"]
    ident = operation.get("id", "")
    return ident.split("//")[-1] if isinstance(ident, str) else ident


def operation_ref(activity, operation):
    slug = operation_slug(operation)
    parts = activity.split("//")
    if len(parts) == 3 and parts[0].startswith("ACT@"):
        return f"OP@{parts[0][4:]}//{parts[1]}//ACT:{parts[2]}//{slug}"
    if len(parts) == 2 and parts[0].startswith("ACT@"):
        return f"OP@{parts[0][4:]}//ACT:{parts[1]}//{slug}"
    raise ValueError(f"Invalid activity reference: {activity}")


def qualify_activity(plan, step):
    """Return the ACT@ reference for a scheduled step in a plan."""
    if step["id"].startswith("ACT@"):
        return step["id"]
    if "exercise" in step:
        return activity_ref(step["exercise"], activity_slug(step))
    return lecture_activity_ref(plan["id"], activity_slug(step))


def operation_ref_for_step(plan, step, operation):
    return operation_ref(qualify_activity(plan, step), operation)


def exercise_part(ref):
    """Return the EX@ reference carried by an exercise, activity, operation or check reference."""
    if not isinstance(ref, str):
        return None
    if ref.startswith("EX@"):
        return ref
    parts = ref.split("//")
    if len(parts) >= 3 and parts[0].startswith(("ACT@", "OP@", "CHECK@")) \
            and parts[0].split("@", 1)[1].startswith("LAB-"):
        return f"EX@{parts[0].split('@', 1)[1]}//{parts[1]}"
    return None


def activity_local(ref):
    parts = ref.split("//")
    if ref.startswith("OP@"):
        return parts[-2].removeprefix("ACT:")
    return parts[-1]


def heading_anchor(ref):
    """GitHub-style anchor for a heading consisting of a single reference."""
    return re.sub(r"[^a-z0-9 -]", "", ref.lower()).replace(" ", "-")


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
    for week, folder in enumerate(folders, 1):
        ident = folder.name
        if ident != f"PLAN-{week:02}":
            raise ValueError(f"Expected PLAN-{week:02} for week {week}, found {ident}")
        path = folder / "plan.ncl"
        if not path.is_file():
            raise ValueError(f"Missing {ident}/plan.ncl")
    plans = {}
    registry = load_registry(root.parent)
    contract = root / "plan.ncl"
    if not contract.is_file():
        contract = PLANS / "plan.ncl"
    for week, folder in enumerate(folders, 1):
        ident = folder.name
        path = folder / "plan.ncl"
        plan = export_nickel(path, contract)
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
        resolve_exercises(plan, design, registry)
        if expected_quiz:
            plan["quiz-questions"] = quiz_questions(expected_quiz, registry)
        plans[key] = plan
    validate(plans, registry, design)
    return plans


def quiz_questions(quiz, registry):
    source = HELPERS.parents[1] / "assessment/quizzes/quiz" / f"{quiz}.ncl"
    spec = export_nickel(source, HELPERS.parent / "assessment/quiz.ncl")
    if spec["id"] != quiz or len(spec["checks"]) != 5:
        raise ValueError(f"{quiz} needs five questions with the correct owner")
    for question in spec["checks"]:
        prepare_check(question, registry)
        if question["competency"] not in registry["items"]:
            raise ValueError(f"Unknown quiz competency at {question['id']}")
    return spec["checks"]


def scheduled_checks(plan):
    return plan.get("quiz-questions", []) + plan.get("checks", [])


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
    if not pin:
        return "unchecked"
    if not (checkout / ".git").exists():
        raise ValueError(f"Expected labs checkout at {pin}")
    if git_output(checkout, "cat-file", "-t", pin) != "commit":
        raise ValueError(f"Missing labs commit {pin}")
    if git_output(checkout, "cat-file", "-t", f"{pin}:{lab}/{directory}") != "tree":
        raise ValueError(f"Missing directory in {lab} at {pin}: {directory}")
    return "verified"


def nickel_error_text(error):
    return ANSI_ESCAPE.sub("", str(error)).strip()


NICKEL_IMPORT = re.compile(r'import\s+"([^"\n]+)"')
EXPORT_CACHE = {}
SOURCE_CACHE = {}


def source_fingerprint(paths):
    """Stat/hash the export and its transitive static imports.

    Callers (and tests) rewrite .ncl files in place, including imported
    files, so the resolved path alone would serve stale results. Changed
    files are re-read and re-parsed; unchanged ones reuse the cached hash.
    Returns None when a source cannot be read, disabling the cache.
    """
    seen = {}
    pending = list(paths)
    while pending:
        path = pending.pop()
        if path in seen:
            continue
        try:
            stat = path.stat()
        except OSError:
            seen[path] = (None, None, None)
            continue
        cached = SOURCE_CACHE.get(str(path))
        if cached and cached[:2] == (stat.st_mtime_ns, stat.st_size):
            digest, imports = cached[2], cached[3]
        else:
            try:
                data = path.read_bytes()
                text = data.decode()
            except (OSError, UnicodeDecodeError):
                return None
            digest = hashlib.sha256(data).digest()
            imports = tuple(NICKEL_IMPORT.findall(text))
            SOURCE_CACHE[str(path)] = (stat.st_mtime_ns, stat.st_size, digest, imports)
        seen[path] = (stat.st_mtime_ns, stat.st_size, digest)
        for reference in imports:
            dependency = Path(reference)
            if not dependency.is_absolute():
                dependency = path.parent / dependency
            pending.append(dependency.resolve())
    return tuple(sorted((str(path), *marker) for path, marker in seen.items()))


def ordered_collections(record):
    """Project named Nickel records to the arrays consumed by renderers."""
    for field in ("activities", "operations", "checks"):
        order = field + "-order"
        if field in record and isinstance(record.get(order), list):
            entries = record[field]
            record[field] = [entries[key] for key in record.pop(order)]
    return record


def lab_contract(checkout, name):
    """Keep the import spelling used by the lab, including symlinked checkouts."""
    local = checkout.absolute().parents[1] / "design/labs" / name
    return local if local.is_file() else HELPERS.parent / "labs" / name


def lab_identity(checkout):
    name = checkout.absolute().name
    if not re.fullmatch(r"lab-[0-9]{2}", name):
        raise ValueError(f"Invalid lab directory {checkout}, expected lab-NN")
    return name.upper()


def lab_source(path):
    """Find the schedule itself or the weekly plan's direct schedule import."""
    if path.parts[-2:] == ("lab", "lab.ncl"):
        return path
    if path.name == "plan.ncl" and path.is_file():
        imports = [path.parent / ref for ref in NICKEL_IMPORT.findall(path.read_text())
                   if Path(ref).parts[-2:] == ("lab", "lab.ncl")]
        if len(imports) > 1:
            raise ValueError(f"{path}: expected one lab import")
        if imports:
            return Path(os.path.abspath(imports[0]))
    return None


def export_nickel(path, contract=None):
    # Callers mutate results (load_plans, index_lab, tests), so the cached
    # pristine value is never handed out: every return is a deep copy.
    resolved = Path(path).resolve()
    # Nickel identifies contracts by import path. Keep the checkout’s symlink spelling
    # so repeated imports share the same registry-to-ID conversion.
    resolved_contract = Path(contract).absolute() if contract else None
    sources = [resolved] + ([resolved_contract] if resolved_contract else [])
    lab = lab_source(resolved)
    if lab:
        identity = lab_identity(lab.parents[1])
        schedule = lab_contract(lab.parents[1], "schedule.ncl")
        sources.append(schedule)
    fingerprint = source_fingerprint(sources)
    key = None
    if fingerprint is not None:
        key = (str(resolved), str(resolved_contract) if resolved_contract else None, fingerprint)
        if key in EXPORT_CACHE:
            return copy.deepcopy(EXPORT_CACHE[key])
    expression = f"import {json.dumps(str(resolved))}"
    if contract:
        expression = f"({expression}) | (import {json.dumps(str(resolved_contract))})"
    if lab:
        qualify = f'(import {json.dumps(str(schedule))}) "{identity}"'
        if lab == resolved:
            expression = f"let source = {expression} in {qualify} source"
        else:
            expression = f'let plan = {expression} in std.record.update "lab" ({qualify} plan.lab) plan'
    # py-nickel searches the process cwd before nested relative imports;
    # run from the file's directory so same-directory imports win.
    cwd = Path.cwd()
    try:
        os.chdir(resolved.parent)
        result = json.loads(nickel_run(expression), object_hook=ordered_collections)
    except NickelException as error:
        raise ValueError(f"{path}: {nickel_error_text(error)}") from error
    finally:
        os.chdir(cwd)
    if key is not None:
        EXPORT_CACHE[key] = result
        return copy.deepcopy(result)
    return result


def load_registry(design):
    path = design / "registry.ncl"
    registry = export_nickel(path if path.is_file() else HELPERS.parent / "registry.ncl")
    registry["level_tools"] = {}
    tools = {term["id"] for term in registry["tools"].values()}
    for competency in registry["competencies"].values():
        for indicator in competency["indicators"].values():
            for level in indicator["levels"].values():
                refs = level["tools"]
                if not distinct(refs) or set(refs) - tools:
                    raise ValueError(f"Invalid tools at {level['id']}")
                registry["level_tools"][level["id"]] = tuple(refs)
    registry["levels"] = set(registry["level_tools"])
    for group in ("concepts", "principles", "tools", "competencies", "examples"):
        registry[group] = {key: term["id"] for key, term in registry[group].items()}
    registry["items"] = {ref for group in ("concepts", "principles", "competencies")
                         for ref in registry[group].values()}
    return registry


def knowledge_actions(record):
    knowledge = record.get("knowledge", [])
    if isinstance(knowledge, list):
        if any(not isinstance(row, dict) or row.keys() != {"item", "actions"}
               or not isinstance(row["item"], str) for row in knowledge):
            raise ValueError(f"Invalid knowledge objectives at {record['id']}")
        actions = {row["item"]: row["actions"] for row in knowledge}
        if len(actions) != len(knowledge):
            raise ValueError(f"Duplicate knowledge objective at {record['id']}")
        return actions
    raise ValueError(f"Invalid knowledge objectives at {record['id']}")


def assessed_levels(op):
    return [ref for ref in operation_targets(op) if ref.startswith("LVL@")]


def check_requirements(op):
    return op["requires"]


def operation_targets(op):
    return op["assesses"]


def check_targets(check):
    """Return each target once in solution order. Missing levels stay unresolved."""
    refs = dict.fromkeys(ref for op in check["operations"] for ref in operation_targets(op))
    return ([ref for ref in refs if not ref.startswith("LVL@")],
            [ref for ref in refs if ref.startswith("LVL@")] or None)


def validate_knowledge(record, links):
    """Actions refine direct links without adding a second occurrence."""
    knowledge = knowledge_actions(record)
    support = record.get("support", "")
    if (not isinstance(record.get("changed-case", False), bool)
            or "support" in record and (not isinstance(support, str) or not support.strip())):
        raise ValueError(f"Invalid knowledge context at {record['id']}")
    for item, actions in knowledge.items():
        if (item not in links or not item.startswith(("CONCEPT@", "PRIN@"))
                or not actions or not distinct(actions)
                or set(actions) - {"recognize", "recall", "explain", "apply"}):
            raise ValueError(f"Invalid knowledge annotation for {item} at {record['id']}")


def prepare_check(check, registry):
    obsolete = check.keys() & {"items", "assesses", "knowledge", "changed-case", "support", "limit", "evidence", "tested-tools"}
    if obsolete:
        raise ValueError(f"Obsolete check fields {sorted(obsolete)} at {check['id']}")
    if (check.get("kind") not in ("Demonstration", "OralExplanation", "WrittenResponse", "ArtifactInspection", "Quiz")
            or not re.fullmatch(rf"CHECK@(?:LAB-[0-9]{{2}}//EX-[0-9]{{2}}|QUIZ-[0-9]{{2}})//{SLUG.pattern}", check["id"])
            or any(not isinstance(check.get(k), str) or not check[k].strip() for k in ("prompt", "expected"))):
        raise ValueError(f"Invalid check at {check['id']}")
    ops = check.get("operations")
    if not isinstance(ops, list) or not ops or check.get("guidance") not in ("guided", "independent", "unknown"):
        raise ValueError(f"Invalid solution at {check['id']}")
    scope, _, name = check["id"].removeprefix("CHECK@").rpartition("//")
    prefix = re.escape(scope)
    quiz = check["id"].startswith("CHECK@QUIZ-")
    allowed = {"key", "id", "action", "result", "requires", "knowledge", "assesses",
               "review-gap" if quiz else "tools"}
    seen = set()
    for op in ops:
        key = op.get("key") if isinstance(op, dict) else None
        if (not isinstance(key, str) or not SLUG.fullmatch(key) or key in seen
                or not isinstance(op.get("id"), str)
                or not re.fullmatch(rf"OP@{prefix}//CHECK:{re.escape(name)}//{key}", op.get("id", ""))
                or op.keys() - allowed
                or any(not isinstance(op.get(k), str) or not op[k].strip() for k in ("action", "result"))
                or not isinstance(op.get("knowledge", []), list)):
            raise ValueError(f"Invalid solution operation at {check['id']}")
        seen.add(key)
        validate_operation_tools(op, registry)
        validate_targets(op, registry)
        if quiz:
            if "review-gap" in op and (op.get("assesses") != [] or not isinstance(op["review-gap"], str)
                                       or not op["review-gap"].strip()):
                raise ValueError(f"Invalid quiz review gap at {op['id']}")
            for ref in op["requires"] + op["assesses"]:
                if ref.startswith("CMP:") or (check.get("no-software") and registry["level_tools"].get(ref)):
                    raise ValueError(f"Unsupported quiz reference at {op['id']}")


def validate_targets(op, registry):
    fields = ("requires", "introduces", "practises", "assesses")
    if any(not distinct(op.get(field, [])) for field in fields):
        raise ValueError(f"Invalid operation references at {op['id']}")
    validate_knowledge(op, registry["items"])
    requires = op.get("requires", [])
    introductions = op.get("introduces", [])
    targets = introductions + op.get("practises", []) + op.get("assesses", [])
    refs = requires + targets
    annotations = knowledge_actions(op)
    levels = registry["levels"]
    for ref in requires + targets:
        if folder := item_folder(ref):
            catalogue_title(ref, folder)
    if (set(refs) - (registry["items"] | levels) or len(refs) != len(set(refs))):
        raise ValueError(f"Unknown or conflicting operation references at {op['id']}")
    if ("requires" not in op
            or "introduces" in op and not introductions
            or not (introductions or "practises" in op or op.get("assesses") or "review-gap" in op)
            or annotations.keys() - set(refs)):
        raise ValueError(f"Missing or mixed operation references at {op['id']}")


def check_levels(check):
    _, levels = check_targets(check)
    if levels is None:
        return "Indicator levels unresolved"
    return "Can assess " + ", ".join(levels)


def prepare_plan(plan, registry):
    """Validate authored fields before lab assembly."""
    if "targets" in plan:
        raise ValueError("Declare proficiency expectations in competency records and levels on operations and checks")
    if plan.keys() & {"lab-pin", "lab_pin", "exercises", "activities"}:
        raise ValueError("lab-pin, exercises and lab activities are derived fields")
    # Plans and lecture records are open contracts. Reject legacy spellings
    # before optional fields silently disappear from the generated reviews.
    for record in (plan, plan.get("lecture", {}), *scheduled(plan)):
        for field in record:
            if "_" in field:
                raise ValueError(f"Use {field.replace('_', '-')} instead of {field} in {plan['id']}")
    for entry in scheduled(plan):
        if isinstance(entry, dict) and re.match(r"(?:EX@LAB-[0-9]{2}//|ACT@LAB-[0-9]{2}//)", str(entry.get("id", ""))):
            raise ValueError("Qualified exercise IDs are reserved for resolved activities")
    for owner in (plan, plan.get("lecture", {}), plan.get("lab", {})):
        reject_check_definitions(owner)


def reject_check_definitions(owner):
    if owner.keys() & {"check", "checks", "check-by-id", "check-order", "checks-order", "checkpoint", "check-evidence", "quiz-questions"}:
        raise ValueError("Only exercises and quizzes can define checks")


def resolve_exercises(plan, design, registry):
    """Build the weekly view from the same validated exercises as the student pages."""
    from labs import index_lab

    exercises = plan["exercises"] = {}
    spec = plan.get("lab", {})
    if "id" not in spec:
        if "exercises" in spec:
            raise ValueError(f"{plan['id']}: import the schedule from lab-NN/lab/lab.ncl")
        return
    ident = f"LAB-{plan['week']:02}"
    if spec["id"] != ident:
        raise ValueError(f"Expected {ident}, found {spec['id']}")
    course = design.parent
    lab = ident.lower()
    index = index_lab(course / "labs" / lab, spec, registry)
    tasks = []
    plan["lab"] = dict(spec, tasks=tasks)
    expanded = []
    checks = []
    for key in spec["exercises"]:
        ref = exercise_ref(ident, key)
        record = index[ref]
        directory = f"lab/exercises/exercise-{key[3:]}"
        draft = record.get("draft", False)
        title = record["student"]["title"]
        tasks.append([record["minutes"], title])
        exercises[ref] = dict(record, lab=lab, directory=directory, title=title,
                              implementation="draft" if draft else "implemented")
        if not draft:
            if "lab-pin" not in plan:
                plan["lab-pin"] = lab_pin(course, lab)
            status = check_directory(course, lab, plan["lab-pin"], directory)
            print(f"{ref} {lab}/{directory} — directory {status}", file=sys.stderr)
        for question in record.get("checkpoint", {}).get("checks", []):
            checks.append(dict(question, checkpoint=ref))
        for step in record.get("activities", []):
            needs = [activity_ref(ref, local) for local in step.get("requires", [])]
            expanded.append(dict(step, id=activity_ref(ref, activity_slug(step)), requires=needs, exercise=ref))
    if checks:
        plan["checks"] = checks
    if expanded:
        plan["activities"] = expanded


def validate(plans, registry=None, design=HELPERS.parent):
    if registry is None:
        registry = load_registry(HELPERS.parent)
    seen = set()
    for key, plan in plans.items():
        lecture = plan.get("lecture", {})
        for group, field in ((lecture, "activities"), (plan, "activities"),
                             (plan, "checks")):
            records = group.get(field, [])
            if not isinstance(records, list) or any(not isinstance(r, dict) for r in records):
                raise ValueError(f"Invalid {field} in {key}")
        for field in ("mentioned-tools", "demonstrated-tools"):
            validate_tool_list(lecture, field)
        for check in plan.get("checks", []):
            prepare_check(check, registry)
        for entry in (plan, *scheduled(plan), *plan.get("checks", [])):
            if entry.keys() & {"variant", "variants", "software-variant", "software_variant"}:
                raise ValueError(f"{key} cannot specify a weekly software variant")
        missing = set(plan["requires"]) - seen
        if missing:
            raise ValueError(f"{key} needs earlier plans for {sorted(missing)}")
        seen.add(key)
        if "check" in plan or "check-evidence" in plan:
            raise ValueError(f"{key} cannot define weekly checks")
        if plan.get("lab", {}).get("tasks") and (lecture or key == "defense"):
            if not (lecture or plan["lab"]).get("focus"):
                raise ValueError(f"Missing session focus in {key}")
            if not plan.get("outcomes", {}).get("expected", {}).get("scope"):
                raise ValueError(f"Missing expected scope in {key}")
        reference = plan.get("exam-reference")
        if reference:
            path = Path(reference)
            if path.is_absolute() or ".." in path.parts or path.suffix != ".md" or not (design / path).is_file():
                raise ValueError(f"Invalid exam reference for {key}: {reference}")
        readings = plan.get("readings", [])
        if not distinct(readings) or any(ref not in wiki_readings() for ref in readings):
            raise ValueError(f"Invalid wiki readings for {key}: {readings}")
        for kind in ("lecture", "lab"):
            session = plan.get(kind, {})
            tasks = session.get("tasks", [])
            minutes = session.get("minutes")
            if session.get("tasks") and minutes is None:
                raise ValueError(f"Missing {kind} budget in {key}")
            if minutes is not None and (type(minutes) is not int or minutes <= 0):
                raise ValueError(f"Invalid {kind} budget in {key}")
            if any(type(m) is not int or m <= 0 or not name for m, name in tasks):
                raise ValueError(f"Invalid {kind} activity in {key}")
            total = sum(m for m, _ in tasks)
            if kind == "lab" and session.get("routine"):
                total += session["routine-minutes"]
            if tasks and minutes is not None and total != minutes:
                raise ValueError(f"{key} allocates {total} of {minutes} {kind} minutes")
        if any(field in plan for field in ("activities", "checks")) or lecture.get("activities"):
            validate_schedule(plan, registry)
            for entry in scheduled(plan) + plan["checks"]:
                needs = entry.keys() & {"software-need", "no-software"}
                inherits = "exercise" in entry or "checkpoint" in entry
                if ("software" in entry or len(needs) > 1 or (inherits and needs) or any(
                        not isinstance(entry[k], str) or not entry[k].strip() for k in needs)):
                    raise ValueError(f"Invalid software need at {entry['id']}")
                if "exercise" in entry and (not isinstance(entry["exercise"], str)
                                            or entry["exercise"] not in plan["exercises"]):
                    raise ValueError(f"Unscheduled exercise at {entry['id']}")
        if {"operation-tools", "operation_tools"} & plan.keys():
            raise ValueError("Declare tools inside each operation")


@cache
def wiki_catalog():
    return build.load(HELPERS.parents[1] / "wiki")


@cache
def wiki_readings():
    catalog = wiki_catalog()
    return {entry["id"]: entry for entry in catalog["topics"] + catalog["examples"]}


def course_terms():
    return wiki_catalog()["course-terms"]


def wiki_term(ref):
    if not isinstance(ref, str) or ref not in course_terms():
        raise ValueError(f"Invalid {str(ref).partition('/')[0]} reference: {ref}")
    return course_terms()[ref]


def wiki_path(ref):
    term = wiki_term(ref)
    return f"../wiki/{term['page']}#{term.get('target', term['key'])}"


def target_parts(ref):
    """Read the owner and local indicator/level path from a validated level ID."""
    owner, separator, path = ref.removeprefix("LVL@").partition("//")
    if not ref.startswith("LVL@") or not separator or "/" not in path:
        raise ValueError(f"Invalid level reference: {ref}")
    return owner, path


def competency_page(ref):
    if not isinstance(ref, str) or not re.fullmatch(r"CMP:[a-z][a-z0-9]*(-[a-z0-9]+)*", ref):
        raise ValueError(f"Invalid CMP reference: {ref}")
    return ref.removeprefix("CMP:") + ".md"


def catalogue_title(ref, folder, root=HELPERS.parent):
    if folder == "wiki":
        return f"{ref} · {wiki_term(ref)['title']}"
    path = Path(folder) / competency_page(ref)
    record = root / path
    if not record.is_file():
        raise ValueError(f"Invalid CMP reference: {ref}")
    title = next((line[2:] for line in record.read_text().splitlines() if line.startswith("# ")), "")
    if not title.startswith(f"{ref} · "):
        raise ValueError(f"Invalid catalogue heading in {path}")
    return title


ITEM_FOLDERS = {"CONCEPT@": "wiki", "PRIN@": "wiki", "CMP:": "competencies/cmp"}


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
        if wiki_term(ref)["kind"] != "tool":
            raise ValueError(f"Invalid tool reference: {ref}")


class ToolClaim(NamedTuple):
    relationship: str
    level: str
    kind: str
    choices: tuple[str, ...]


@cache
def level_tools():
    return load_registry(HELPERS.parent)["level_tools"]


def tool_claims(op, registry=None):
    """Emit each required tool separately. Read legacy bindings for levels with empty lists."""
    declared = level_tools() if registry is None else registry["level_tools"]
    bindings = {b["level"]: tuple(b["choices"]) for b in op.get("tools", {}).get("bindings", [])}
    for relationship in ("requires", "introduces", "practises", "assesses"):
        for level in op.get(relationship, []):
            if not level.startswith("LVL@"):
                continue
            if declared.get(level):
                for tool in declared[level]:
                    yield ToolClaim(relationship, level, "level", (tool,))
            elif level in bindings:
                choices = bindings[level]
                kind = "one of" if len(choices) > 1 else "example" if choices else "supplied or saved"
                yield ToolClaim(relationship, level, kind, choices)
            elif level in declared and "tools" not in op:
                yield ToolClaim(relationship, level, "tool-free", ())


def unresolved_tools(op):
    """Legacy broad targets need review. Exact levels and knowledge stand alone."""
    return "tools" not in op and any(
        ref.startswith("CMP:") for field in ("requires", "introduces", "practises", "assesses")
        for ref in op.get(field, [])
    )


def operation_tools(op):
    """Definite environment needs, independent of the evidence a learner supplies."""
    return op.get("tools", {}).get("environment", [])


def validate_operation_tools(op, registry):
    if "tools" not in op:
        return
    tools = op["tools"]
    if (not isinstance(tools, dict) or "environment" not in tools
            or tools.keys() - {"environment", "optional", "bindings", "evidence"}):
        raise ValueError(f"Invalid tool selection at {op['id']}")
    registry = registry if registry is not None else load_registry(HELPERS.parent)
    known = set(registry["tools"].values())
    for field in ("environment", "optional"):
        validate_tool_list(tools, field)
    refs = operation_tools(op) + tools.get("optional", [])
    if not distinct(refs) or set(refs) - known:
        raise ValueError(f"Unknown or overlapping tools at {op['id']}")
    bindings = tools.get("bindings", [])
    available = {ref for rel in ("requires", "introduces", "practises", "assesses")
                 for ref in op.get(rel, []) if isinstance(ref, str)} & registry["levels"]
    if not isinstance(bindings, list):
        raise ValueError(f"Invalid bindings at {op['id']}")
    for binding in bindings:
        if (not isinstance(binding, dict) or binding.keys() != {"level", "choices"}
                or not isinstance(binding["level"], str) or binding["level"] not in available
                or not distinct(binding["choices"]) or set(binding["choices"]) - known
                or len(binding["choices"]) > 1 and set(binding["choices"]) & set(operation_tools(op))):
            raise ValueError(f"Invalid tool binding at {op['id']}")
        # Existing operations may still name one of the tools the level requires.
        required = registry["level_tools"][binding["level"]]
        if required and (len(binding["choices"]) != 1 or binding["choices"][0] not in required):
            raise ValueError(f"Invalid tool binding at {op['id']}")
        available.remove(binding["level"])
    details = tools.get("evidence", [])
    fields = {"item", "scope", "scope_id", "performance", "support", "source", "locator"}
    seen = set()
    if not isinstance(details, list):
        raise ValueError(f"Invalid tool details at {op['id']}")
    for detail in details:
        if (not isinstance(detail, dict) or detail.keys() - fields
                or any(not isinstance(v, str) or not v.strip() for v in detail.values())
                or detail.get("item") not in refs or detail["item"] in seen
                or "scope_id" in detail and not SLUG.fullmatch(detail["scope_id"])
                or detail.get("performance", "unknown") not in
                ("recognize", "explain", "procedure", "apply", "changed-case", "unknown")):
            raise ValueError(f"Invalid tool details at {op['id']}")
        seen.add(detail["item"])


def assessed_tool_operations(check):
    """Group evidence in solution order, keeping partial declarations visible."""
    ops = check.get("operations", [])
    complete = bool(ops)
    evidence = {}
    for op in ops:
        if unresolved_tools(op):
            complete = False
        for claim in tool_claims(op):
            if claim.relationship == "assesses" and len(claim.choices) == 1:
                evidence.setdefault(claim.choices[0], []).append(op)
    return evidence, complete


def check_tools(check):
    """Return distinct assessed tools and whether the declaration is complete."""
    evidence, complete = assessed_tool_operations(check)
    return list(evidence), complete


def operation_learning(op):
    """Keep assumed knowledge separate from the guidance for performing the action."""
    for field, role in (("requires", "assume"), ("introduces", "introduce")):
        for ref in op.get(field, []):
            yield ref, role

    for ref in op.get("practises", []):
        yield ref, op["role"] if op["role"] in ("guided", "independent") else "practise"


def entry_requirements(activities):
    """Find prior learning needed before an ordered activity or exercise begins."""
    needed, prepared = set(), set()
    for activity in activities:
        teaching = activity.get("teaching", {})
        needed.update(ref for ref, role in teaching.items() if role == "assume" and ref not in prepared)
        for op in activity_operations(activity):
            for ref, role in operation_learning(op):
                if role != "assume":
                    prepared.add(ref)
                elif ref not in prepared:
                    needed.add(ref)
        # A whole-activity link has no position within its sequence.
        prepared.update(ref for ref, role in teaching.items() if role != "assume")
    return sorted(needed)


@cache
def catalogue_levels():
    return load_registry(HELPERS.parent)["levels"]


def validate_operation(op, actor, location, registry=None):
    learning = ("requires", "introduces", "practises")
    ident = op.get("id") if isinstance(op, dict) else None
    slug = ident.split("//")[-1] if isinstance(ident, str) else ""
    allowed = {"id", "key", "action", "result", "role", "tools", "knowledge", "changed-case", *learning}
    if isinstance(ident, str) and ident.startswith("OP@LAB-"):
        allowed.update({"student-section", "guidance", "troubleshooting"})
    else:
        allowed.add("support")
    if actor == "staff":
        allowed.remove("practises")
        allowed.add("observations")
    if (actor not in ("student", "staff") or not isinstance(op, dict) or op.keys() - allowed
            or "observations" in op and (not isinstance(op["observations"], list) or not op["observations"]
                or any(not isinstance(text, str) or not text.strip() for text in op["observations"]))
            or not isinstance(ident, str)
            or not OPERATION_ID.fullmatch(ident)
            or op.get("key", slug) != slug
            or any(not isinstance(op.get(k), str) or not op[k].strip()
                   for k in ("action", "result"))):
        raise ValueError(f"Invalid operation at {location}")
    role = op.get("role")
    if (not isinstance(role, str) or role not in ACTIVITY_ROLES
            or actor == "staff" and role != "introduce"):
        raise ValueError(f"Invalid operation role at {location}")
    validate_operation_tools(op, registry)
    validate_targets(op, registry if registry is not None else load_registry(HELPERS.parent))


def validate_lecture_details(step, actor, ident):
    if not isinstance(step.get("support"), str) or not step["support"].strip():
        raise ValueError(f"Missing support at {ident}")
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


def validate_activity(step, lecture, step_ref, registry=None):
    ident = step["id"]
    slug = ident.split("//")[-1] if isinstance(ident, str) else ""
    if not isinstance(ident, str) or not ACTIVITY_ID.fullmatch(ident) or step.get("key", slug) != slug:
        raise ValueError(f"Invalid activity key at {ident}")
    actor = step.get("actor", None if lecture else "student")
    if actor not in ("staff", "student"):
        raise ValueError(f"Invalid actor at {ident}")
    if type(step.get("minutes")) is not int or step["minutes"] <= 0:
        raise ValueError(f"Invalid duration at {ident}")
    if not isinstance(step.get("task"), str) or not step["task"].strip():
        raise ValueError(f"Missing task at {ident}")
    if lecture:
        validate_lecture_details(step, actor, ident)
    else:
        removed = {"problem", "support", "supplied", "decisions", "results", "teaching"} & step.keys()
        if removed:
            raise ValueError(f"Invalid lab activity fields at {ident}: {sorted(removed)}")
    ops = activity_operations(step)
    legacy = {"no-operation", "operation-tools", "no_operation", "operation_tools"}
    if not isinstance(ops, list) or not ops or legacy & step.keys():
        raise ValueError(f"Invalid operation mapping for {ident}")
    slugs = [operation_slug(op) for op in ops if isinstance(op, dict)]
    if len(slugs) != len(set(slugs)):
        raise ValueError(f"Duplicate operation slug at {ident}")
    for op in ops:
        slug = operation_slug(op) if isinstance(op, dict) else None
        location = f"{ident}//{slug}" if slug else ident
        validate_operation(op, actor, location, registry)
        if op["id"].startswith("OP@"):
            expected = operation_ref(step_ref, op)
            if op["id"] != expected:
                raise ValueError(f"{step_ref}: expected {expected}, found {op['id']}")


def validate_schedule(plan, registry=None):
    if registry is None:
        registry = load_registry(HELPERS.parent)
    key = plan["key"]
    lecture = plan.get("lecture", {})
    lecture_steps = lecture.get("activities", [])
    activities = plan.get("activities", [])
    checks = plan.get("checks", [])
    steps_in_order = scheduled(plan)
    if not activities or not checks or not plan.get("lab", {}).get("tasks"):
        raise ValueError(f"Incomplete detailed schedule in {key}")
    ids = set()
    for item in steps_in_order + checks:
        if not isinstance(item.get("id"), str) or not item["id"].strip() or item["id"] in ids:
            raise ValueError(f"Missing or duplicate ID: {item.get('id')}")
        ids.add(item["id"])

    earlier = set()
    for position, step in enumerate(steps_in_order):
        in_lecture = position < len(lecture_steps)
        ref = lecture_activity_ref(plan["id"], activity_slug(step)) if in_lecture else step["id"]
        validate_activity(step, in_lecture, ref, registry)
        if in_lecture and "exercise" in step:
            raise ValueError(f"Unscheduled exercise on lecture activity at {step['id']}")
        needs = step.get("requires", [])
        if not in_lecture and needs and any(
                exercise_part(ref) != step.get("exercise") for ref in needs):
            raise ValueError(f"Expected local prerequisites for {step['id']}")
        if not distinct(needs) or set(needs) - earlier:
            raise ValueError(f"Expected earlier activities for {step['id']}")
        earlier.add(step["id"])
    if lecture_steps and sum(a["minutes"] for a in lecture_steps) != lecture.get("minutes"):
        raise ValueError(f"{key} activity minutes disagree with lecture budget")

    expected_checks = []
    for ref, record in plan["exercises"].items():
        questions = record.get("checkpoint", {}).get("checks", [])
        if not questions and record.get("implementation") != "draft":
            raise ValueError(f"{ref}: missing checkpoint questions")
        expected_checks.extend((q["id"], ref) for q in questions)
    actual = [(c["id"], c.get("checkpoint")) for c in checks]
    if actual != expected_checks:
        raise ValueError(f"Invalid checkpoint ownership or order in {key}")
    expected = [ref for ref, record in plan["exercises"].items()
                for _ in record.get("activities", [])]
    if [step.get("exercise") for step in activities] != expected:
        raise ValueError("Invalid exercise order or unscheduled activity")
    for ref, record in plan["exercises"].items():
        total = sum(step["minutes"] for step in activities if step["exercise"] == ref)
        if record.get("activities") and total != record["minutes"]:
            raise ValueError(f"{ref} activity minutes disagree with exercise budget")


def verify_checkout(course):
    """Check the same lab inputs for validation and every weekly renderer."""
    labs = course / "labs"
    if not labs.is_dir() or not any(labs.iterdir()):
        raise ValueError("Missing labs checkout. Run git submodule update --init --checkout -- labs")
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
    """Validate lecture sessions and weekly plans with the pinned labs checkout."""
    course = root.parents[1]
    registry = load_registry(root.parent)
    for source in sorted((course / "lectures").glob("lecture-*/session.ncl")):
        session = export_nickel(source)
        if type(session.get("minutes")) is not int or session["minutes"] <= 0:
            raise ValueError(f"{source}: invalid lecture budget")
        if not isinstance(session.get("focus"), str) or not session["focus"].strip():
            raise ValueError(f"{source}: missing lecture focus")
        slides = session.get("slides")
        if slides is not None:
            ids = [slide.get("id") if isinstance(slide, dict) else None for slide in slides]
            if not slides or len(ids) != len(set(ids)) or not all(isinstance(i, str) and SLUG.fullmatch(i) for i in ids):
                raise ValueError(f"{source}: duplicate, missing or invalid slide id")
            taught = set()
            for slide in slides:
                phase = slide.get("boppps")
                if phase is not None and phase not in BOPPPS_PHASES:
                    raise ValueError(f"{source}: invalid BOPPPS phase {phase} at {slide['id']}")
                for ref, role in slide.get("teaching", {}).items():
                    folder = item_folder(ref)
                    if not folder or role not in ACTIVITY_ROLES:
                        raise ValueError(f"{source}: invalid slide teaching {ref} ({role}) at {slide['id']}")
                    catalogue_title(ref, folder)
                    taught.add(ref)
            expected = set(session.get("introduce", [])) or {
                ref for step in session.get("activities", []) for ref in step.get("teaching", {})}
            if expected and taught != expected:
                raise ValueError(
                    f"{source}: slide teaching {sorted(taught)} disagrees with introduce roll-up {sorted(expected)}")
        if "activities" not in session:
            continue
        earlier = set()
        plan_id = "PLAN-" + source.parent.name.removeprefix("lecture-")
        for step in session["activities"]:
            validate_activity(step, True, lecture_activity_ref(plan_id, activity_slug(step)), registry)
            if step["id"] in earlier or set(step.get("requires", [])) - earlier:
                raise ValueError(f"{source}: invalid activity order at {step['id']}")
            earlier.add(step["id"])
        if sum(step["minutes"] for step in session["activities"]) != session["minutes"]:
            raise ValueError(f"{source}: activity minutes disagree with lecture budget")

    plans = load_plans(root)
    return f"Validated {len(plans)} weekly plans."


if __name__ == "__main__":
    try:
        print(check_sources())
    except ValueError as error:
        sys.exit(str(error))
