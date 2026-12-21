# SET course constraints

Each record states one constraint.
Set `origin` in the frontmatter of each active record.

- `given` — The constraint comes from confirmed conditions, resource limits or course requirements.
- `derived` — The constraint follows from those limits, [assumptions](../assumptions/README.md) or the current plan.

When a premise changes, review the linked [course decisions](../course-decisions/README.md).

## Index

Cite a course constraint by its link, for example [SET CON-001](con/CON-001.md).
Product repositories assign their own constraint IDs.

IDs follow creation order, so numbers within a topic may have gaps.
Assign the next ID after the highest issued number, create `con/CON-NNN.md` and link it under the relevant topic below.
Keep the ID when moving or renaming a record and never reuse a retired ID.

Set `status` in frontmatter to `active` or `retired`.
State the given conditions or link the premises of a derived limit.
Explain how the limit affects the course and link the relevant decisions.

A [pain point](../pain-points/README.md) can explain why a limit matters.
Always state the condition or derivation that makes the limit binding.

### Students and outcomes

- [CON-001](con/CON-001.md) — Preparation for different SWP roles
- [CON-002](con/CON-002.md) — Entry skills
- [CON-017](con/CON-017.md) — Time to learn required tools
- [CON-003](con/CON-003.md) — AI assistance in labs and exams
- [CON-018](con/CON-018.md) — Feasibility without AI
- [CON-004](con/CON-004.md) — A system students can understand
- [CON-005](con/CON-005.md) — Consistent delivery across instructors

### Time and staffing

- [CON-006](con/CON-006.md) — Course workload
- [CON-007](con/CON-007.md) — Setup and investigation time
- [CON-008](con/CON-008.md) — Quiz and exam timetable
- [CON-009](con/CON-009.md) — Group staffing
- [CON-019](con/CON-019.md) — Defense capacity

### Environment and assessment

- [CON-010](con/CON-010.md) — Personal laptops and operating systems
- [CON-011](con/CON-011.md) — Staging VM resources
- [CON-012](con/CON-012.md) — Deployment access
- [CON-013](con/CON-013.md) — Evidence of individual authorship
- [CON-014](con/CON-014.md) — Official gradebook
- [CON-015](con/CON-015.md) — Personal forks for practice labs (retired)
- [CON-016](con/CON-016.md) — Limits of supervision on personal laptops
