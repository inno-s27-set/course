"""Validate a lab checkout and resolve stable lab, exercise and activity IDs."""
import argparse
from pathlib import Path
import re

from plans import HELPERS, ROUTINE, export_nickel, operation_learning, validate_activity


def check_refs(owner, refs, known):
    missing = set(refs).difference(known)
    if missing:
        raise ValueError(f"{owner}: unknown or out-of-order references {sorted(missing)}")


def add(index, key, value):
    if key in index:
        raise ValueError(f"Duplicate ID {key}")
    index[key] = value


def index_scope(scope, outcomes, activities, registry, index):
    """Outcome and activity prerequisites refer to earlier entries of their own kind."""
    local = {}
    for outcome in outcomes:
        key = outcome["id"]
        check_refs(key, outcome["requires"], local)
        check_refs(key, outcome["targets"], registry["competencies"].values())
        check_refs(key, outcome.get("items", []), registry["items"])
        add(local, key, outcome)

    earlier = set()
    for step in activities:
        ref = f"{scope}/{step['id']}"
        check_refs(ref, step["outcomes"], local)
        check_refs(ref, step.get("requires", []), earlier)
        check_refs(ref, step.get("teaching", {}), registry["items"])
        validate_activity(step, lecture=False)
        for op in step["operations"]:
            check_refs(ref, (item for item, _ in operation_learning(op)), registry["items"])
            check_refs(ref, op.get("tools", []), registry["tools"].values())
        add(index, ref, step)
        earlier.add(step["id"])


def read_exercise(root, ident, key, index):
    ref = f"{ident}/{key}"
    path = root / "exercises" / f"exercise-{key[3:]}" / "exercise.ncl"
    if not path.is_file():
        raise ValueError(f"Missing {ref} at {path}")
    exercise = export_nickel(path, HELPERS.parent / "labs/spec.ncl")
    if exercise["id"] != key:
        raise ValueError(f"{path}: expected {key}, found {exercise['id']}")
    add(index, ref, exercise)
    return exercise


def load_lab(checkout):
    root = checkout / "lab"
    design = HELPERS.parent
    lab = export_nickel(root / "lab.ncl", design / "labs/lab.ncl")
    registry = export_nickel(design / "registry.ncl")
    registry["items"] = {ref for group in ("concepts", "principles", "competencies")
                         for ref in registry[group].values()}
    ident = lab["id"]
    folder = checkout.absolute().name
    if re.fullmatch(r"lab-[0-9]{2}", folder) and folder != ident.lower():
        raise ValueError(f"{checkout}: unexpected lab ID {ident}")
    check_refs(ident, lab["stack"], registry["tools"].values())
    index = {ident: lab}
    total = lab["routine_minutes"]
    shared = sum(minutes for minutes, _ in ROUTINE)
    if total not in (0, shared):
        raise ValueError(f"{ident}: shared routine must be 0 or {shared} minutes")
    for key in lab["exercises"]:
        exercise = read_exercise(root, ident, key, index)
        ref = f"{ident}/{key}"
        total += exercise["minutes"]
        check_refs(ref, exercise.get("requires", []), registry["items"])
        steps = exercise.get("activities", [])
        if steps and sum(step["minutes"] for step in steps) != exercise["minutes"]:
            raise ValueError(f"{ref}: activity minutes disagree with exercise budget")
        index_scope(ref, exercise.get("outcomes", []), steps, registry, index)

    if total != lab["minutes"]:
        raise ValueError(f"{ident}: allocated {total} of {lab['minutes']} minutes")
    return index


def resolve(course, ref):
    lab = ref.split("/")[0]
    if not re.fullmatch(r"LAB-[0-9]{2}", lab):
        raise ValueError(f"Invalid lab ID {lab}")
    index = load_lab(course / "labs" / lab.lower())
    if ref not in index:
        raise ValueError(f"Unknown lab reference {ref}")
    return index[ref]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path, help="Lab repository containing lab/lab.ncl")
    try:
        for key in load_lab(parser.parse_args().checkout):
            print(key)
    except ValueError as error:
        parser.error(str(error))
