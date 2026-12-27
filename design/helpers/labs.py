"""Validate a lab checkout and resolve stable lab, exercise and activity IDs."""
import argparse
from pathlib import Path
import re

from plans import HELPERS, ROUTINE, activity_ref, activity_slug, exercise_ref, exercise_slug, export_nickel, load_registry, operation_learning, operation_ref, prepare_check, validate_activity, validate_exercise


def check_refs(owner, refs, known):
    missing = set(refs).difference(known)
    if missing:
        raise ValueError(f"{owner}: unknown or out-of-order references {sorted(missing)}")


def add(index, key, value):
    if key in index:
        raise ValueError(f"Duplicate ID {key}")
    index[key] = value


def index_activities(scope, activities, registry, index):
    """Validate local activity prerequisites and catalogue references."""
    earlier = set()
    for step in activities:
        ref = activity_ref(scope, activity_slug(step))
        if isinstance(step["id"], str) and step["id"].startswith("ACT@") and step["id"] != ref:
            raise ValueError(f"{ref}: expected {ref}, found {step['id']}")
        check_refs(ref, step.get("requires", []), earlier)
        check_refs(ref, step.get("teaching", {}), registry["items"])
        validate_activity(step, lecture=False, step_ref=ref, registry=registry)
        for op in step["operations"]:
            check_refs(ref, (item for item, _ in operation_learning(op)), registry["items"] | registry["levels"])
            check_refs(ref, op.get("tools", []), registry["tools"].values())
            add(index, operation_ref(ref, op), op)
        add(index, ref, step)
        earlier.add(activity_slug(step))


def lab_contract(checkout, name):
    """Use the same import path as the lab, including in isolated checkouts."""
    local = checkout.resolve().parents[1] / "design/labs" / name
    return local if local.is_file() else HELPERS.parent / "labs" / name


def load_lab(checkout):
    root = checkout / "lab"
    lab = export_nickel(root / "lab.ncl", lab_contract(checkout, "lab.ncl"))
    return index_lab(checkout, lab)


def index_lab(checkout, lab, registry=None):
    """Validate and index exercises against an already evaluated schedule."""
    if registry is None:
        registry = load_registry(checkout.resolve().parents[1] / "design")
    ident = lab["id"]
    folder = checkout.absolute().name
    if re.fullmatch(r"lab-[0-9]{2}", folder) and folder != ident.lower():
        raise ValueError(f"{checkout}: unexpected lab ID {ident}")
    check_refs(ident, lab["stack"], registry["tools"].values())
    index = {ident: lab}
    for check in lab.get("checks", []):
        if "checkpoint" in check:
            raise ValueError(f"{ident}: put practical checkpoints in the owning exercise")
        prepare_check(check, registry)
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
        index_activities(ref, steps, registry, index)
        questions = exercise.get("checkpoint", {}).get("checks", [])
        if not questions and not exercise.get("draft"):
            raise ValueError(f"{ref}: missing checkpoint questions")
        for check in questions:
            expected = f"CHECK@{ref[3:]}//{check['key']}"
            if check["id"] != expected:
                raise ValueError(f"{ref}: expected {expected}, found {check['id']}")
            prepare_check(check, registry)
            add(index, expected, check)
            for op in check.get("operations", []):
                add(index, op["id"], op)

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
