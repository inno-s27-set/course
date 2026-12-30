"""Print only aggregate counts and fingerprints for comparison across migrations."""
import hashlib
import json

from course_evidence import CourseEvidence
from render.progression import progression
from render.render_scope import topic_coverage


def digest(rows):
    # Preserve multiplicity, ignoring only the order of the outer query.
    values = sorted(json.dumps(tuple(row), sort_keys=True) for row in rows)
    return len(values), hashlib.sha256("\n".join(values).encode()).hexdigest()


def events(course):
    return digest((e.at, e.item, e.role, e.actions, e.evidence, e.guidance, e.source, e.unresolved)
                  for e in course.events)


def comparison(snapshot):
    plans = snapshot.plans
    with snapshot.database() as db:
        result = {table: digest(db.execute(f"SELECT * FROM {table}"))
                  for table in ("coverage", "mapping", "progression", "membership")}
    result.update(
        preparation=events(snapshot.preparation),
        scheduled=events(snapshot.scheduled),
        findings=digest(([(e.source, e.item, e.role) for e in d.path],
                         d.introduction, d.preparation, d.severity, d.cycle)
                        for d in snapshot.preparation.demands),
        teaching=digest((ident, *row) for ident, rows in snapshot.teaching.items() for row in rows),
        reports=digest([
            (topic_coverage(plans, snapshot.members, snapshot=snapshot),),
            (progression(plans, snapshot.records, snapshot.knowledge, course=snapshot.scheduled),),
        ]),
    )
    return result


if __name__ == "__main__":
    print(json.dumps(comparison(CourseEvidence.load()), sort_keys=True, indent=2))
