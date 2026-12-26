"""Validate a lab checkout and resolve stable lab, exercise and activity IDs."""
import argparse
from pathlib import Path
import re

from plans import HELPERS, ROUTINE, activity_ref, activity_slug, exercise_ref, exercise_slug, export_nickel, load_registry, localize_outcomes, operation_learning, operation_ref, prepare_check, validate_activity, validate_exercise


def check_refs(owner, refs, known):
    missing = set(refs).difference(known)
    if missing:
        raise ValueError(f"{owner}: unknown or out-of-order references {sorted(missing)}")


def add(index, key, value):
    if key in index:
        raise ValueError(f"Duplicate ID {key}")
    index[key] = value


def index_activities(scope, activities, registry, index):
    """Resolve activity prerequisites here. The weekly plan resolves outcomes."""
    earlier = set()
    for step in activities:
        ref = activity_ref(scope, activity_slug(step))
        if isinstance(step["id"], str) and step["id"].startswith("ACT@") and step["id"] != ref:
            raise ValueError(f"{ref}: expected {ref}, found {step['id']}")
        check_refs(ref, step.get("requires", []), earlier)
        check_refs(ref, step.get("teaching", {}), registry["items"])
        validate_activity(step, lecture=False, step_ref=ref)
        for op in step["operations"]:
            check_refs(ref, (item for item, _ in operation_learning(op)), registry["items"] | registry["levels"])
            check_refs(ref, op.get("tools", []), registry["tools"].values())
            add(index, operation_ref(ref, op), op)
        add(index, ref, step)
        earlier.add(activity_slug(step))


def load_lab(checkout):
    root = checkout / "lab"
    lab = export_nickel(root / "lab.ncl", HELPERS.parent / "labs/lab.ncl")
    return index_lab(checkout, lab)


def index_lab(checkout, lab):
    """Validate and index exercises against an already evaluated schedule."""
    design = HELPERS.parent
    registry = load_registry(design)
    registry["items"] = {ref for group in ("concepts", "principles", "competencies")
                         for ref in registry[group].values()}
    ident = lab["id"]
    folder = checkout.absolute().name
    if re.fullmatch(r"lab-[0-9]{2}", folder) and folder != ident.lower():
        raise ValueError(f"{checkout}: unexpected lab ID {ident}")
    check_refs(ident, lab["stack"], registry["tools"].values())
    index = {ident: lab}
    plan_id = f"PLAN-{ident[4:]}"
    for check in lab.get("checks", []):
        if "checkpoint" in check:
            raise ValueError(f"{ident}: put practical checkpoints in the owning exercise")
        prepare_check(check, plan_id, registry)
    total = lab["routine-minutes"]
    shared = sum(minutes for minutes, _ in ROUTINE)
    if total not in (0, shared):
        raise ValueError(f"{ident}: shared routine must be 0 or {shared} minutes")
    lab["exercises"] = dict(sorted(lab["exercises"].items()))
    for key, exercise in lab["exercises"].items():
        ref = exercise_ref(ident, key)
        if exercise_slug(exercise) != key:
            raise ValueError(f"{ident}: expected {key}, found {exercise['id']}")
        if isinstance(exercise["id"], str) and exercise["id"].startswith("EX@") and exercise["id"] != ref:
            raise ValueError(f"{ref}: expected {ref}, found {exercise['id']}")
        validate_exercise(exercise)
        add(index, ref, exercise)
        total += exercise["minutes"]
        check_refs(ref, exercise.get("requires", []), registry["items"])
        steps = exercise.get("activities", [])
        if steps and sum(step["minutes"] for step in steps) != exercise["minutes"]:
            raise ValueError(f"{ref}: activity minutes disagree with exercise budget")
        for step in steps:
            localize_outcomes(step, plan_id)
        index_activities(ref, steps, registry, index)
        questions = exercise.get("checkpoint", {}).get("checks", [])
        if not questions and not exercise.get("draft"):
            raise ValueError(f"{ref}: missing checkpoint questions")
        for check in questions:
            expected = f"CHECK@{ref[3:]}//{check['key']}"
            if check["id"] != expected:
                raise ValueError(f"{ref}: expected {expected}, found {check['id']}")
            prepare_check(check, plan_id, registry)
            add(index, expected, check)

    if total != lab["minutes"]:
        raise ValueError(f"{ident}: allocated {total} of {lab['minutes']} minutes")
    return index


def resolve(course, ref):
    match = re.match(r"(?:(?:EX|ACT|CAP|OP|CHECK)@)?(LAB-[0-9]{2})(?://|$)", ref)
    lab = match.group(1) if match else ref.split("/")[0].split("//")[0]
    if not match:
        raise ValueError(f"Invalid lab ID {lab}")
    index = load_lab(course / "labs" / lab.lower())
    if ref not in index:
        raise ValueError(f"Unknown lab reference {ref}")
    return index[ref]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path, help="Lab repository containing lab/lab.ncl")
    try:
        for key, record in load_lab(parser.parse_args().checkout).items():
            incomplete = record.get("draft") and "checkpoint" not in record
            print(f"{key} — incomplete checkpoint" if incomplete else key)
    except ValueError as error:
        parser.error(str(error))
