"""Validate EX sources and export their declared teaching and competency links."""
import argparse
import json

from plans import (HELPERS, ITEM_FOLDERS, catalogue_title, entry_requirements, exercise_source,
                   operation_learning, validate_activity, validate_exercise)


def metadata(ref, record):
    """Index declared references without inferring practice from outcome membership."""
    outcomes = record.get("outcomes", [])
    activities = record.get("activities", [])
    targets = {entry["id"]: entry["targets"] for entry in outcomes}
    if len(targets) != len(outcomes):
        raise ValueError(f"Duplicate outcome ID in {ref}")
    items = set(record.get("teaching", {}))
    for outcome in outcomes:
        items.update(outcome.get("items", []))
    indexed = []
    seen = set()
    external = set()
    tools = set()
    for step in activities:
        if step["id"] in seen or not seen.issuperset(step.get("requires", [])):
            raise ValueError(f"Duplicate activity or missing earlier prerequisite at {ref}/{step['id']}")
        seen.add(step["id"])
        validate_activity(step, False)
        items.update(step.get("teaching", {}))
        for op in step["operations"]:
            items.update(ref for ref, _ in operation_learning(op))
            tools.update(op.get("tools", []))
        external.update(set(step["outcomes"]) - targets.keys())
        linked = {target for key in step["outcomes"] for target in targets.get(key, [])}
        indexed.append({**step, "competencies": sorted(linked),
                        "entry_requirements": entry_requirements([step])})
    for item in sorted(items):
        catalogue_title(item, ITEM_FOLDERS[item.partition("-")[0]])
    competencies = sorted({cmp for refs in targets.values() for cmp in refs})
    for cmp in competencies:
        catalogue_title(cmp, "competencies/cmp")
    return {
        **record,
        "concepts": sorted(i for i in items if i.startswith("CONCEPT-")),
        "principles": sorted(i for i in items if i.startswith("PRIN-")),
        "entry_requirements": entry_requirements(activities),
        "learning_competencies": sorted(i for i in items if i.startswith("CMP-")),
        "tools": sorted(tools),
        "competencies": competencies,
        "external_outcomes": sorted(external),
        "outcomes": outcomes,
        "activities": indexed,
    }


def catalogue(design=HELPERS.parent):
    records = {}
    for source in sorted((design / "exercises/ex").glob("EX-*.ncl")):
        ref = source.stem
        record = exercise_source(ref, design)
        if "lab" in record:
            validate_exercise(ref, record)
        records[ref] = metadata(ref, record)
    if not records:
        raise ValueError(f"No exercise sources in {design}/exercises/ex")
    return records


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    try:
        print(json.dumps(catalogue(), ensure_ascii=False, indent=2))
    except ValueError as error:
        parser.error(str(error))
