"""List tagged problems and their locations in evaluated teaching materials."""
import argparse
import json
from pathlib import Path
import sys

from plans import HELPERS, export_nickel, export_plan


def problems(value, path=()):
    """Walk records and arrays, retaining the path even for identical cases."""
    if isinstance(value, dict):
        if value.get("kind") == "Problem":
            yield path, value
        for key, child in value.items():
            yield from problems(child, (*path, key))
    elif isinstance(value, list):
        for index, child in enumerate(value):
            yield from problems(child, (*path, index))


def sources(course):
    design = HELPERS.parent
    for pattern, contract in (
        ("design/plans/plan/PLAN-*/plan.ncl", design / "plans/plan.ncl"),
        ("lectures/lecture-*/session.ncl", design / "plans/session.ncl"),
        ("lectures/lecture-*/lecture.ncl", None),
        ("labs/lab-*/lab/lab.ncl", design / "labs/lab.ncl"),
        ("labs/lab-*/lab/exercises/*/exercise.ncl", design / "labs/spec.ncl"),
    ):
        for source in sorted(course.glob(pattern)):
            yield source, contract


def discover(course, extra=()):
    cases = {}
    inputs = dict(sources(course))
    for source in extra:
        inputs.setdefault(source.resolve(), None)
    for source, contract in inputs.items():
        name = source.relative_to(course) if source.is_relative_to(course) else source
        data = export_plan(source) if contract == HELPERS.parent / "plans/plan.ncl" else export_nickel(source, contract)
        for path, case in problems(data):
            key = json.dumps(case, sort_keys=True)
            entry = cases.setdefault(key, {"problem": case, "locations": []})
            entry["locations"].append({"source": str(name), "path": path})
    return list(cases.values())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("extra", nargs="*", type=Path, help="additional exportable Nickel sources")
    args = parser.parse_args()
    course = HELPERS.parents[1]
    if not any(course.glob("labs/lab-*/lab/lab.ncl")):
        print("Labs unavailable. Only public sources and explicit inputs are included.", file=sys.stderr)
    try:
        print(json.dumps(discover(course, args.extra), ensure_ascii=False, indent=2))
    except ValueError as error:
        parser.error(str(error))
