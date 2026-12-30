# Sources for preparation before use

Each [weekly plan](../../plans/README.md) declares [assumptions and expected outcomes](../../helpers/README.md#weekly-intent).
Reference [background claims](../../assumptions/coverage.ncl) by key in `inputs.assumed.background`.
The [instructor report](../../views/preparation.md) shows each claim with its scope and source.
The [student revision guide](../../../students/revision.md) uses public teaching opportunities only.
Keep observations with the evidence that identifies who performed which action and with what support.

The [prerequisite graph](../prerequisites.ncl) collects shared requirements from wiki terms and SET requirements from [competency expectations](../competencies.ncl).
It applies to every week.
Keep requirements specific to one decision with its operation, as described in the [authoring guide](../../helpers/README.md#review-preparation-before-use).

The [instructor views comparison](instructor-views.md) records the eleven-week checks and migration destinations before report retirement.
The [historical findings](findings.md) and [migration comparison](inventory.md#results-after-migration) describe earlier versions of the reports.
Track unresolved assessment paths in TASK-192 with their sources and limits.
A missing mapping cannot establish either a curriculum gap or readiness.

An explicit `introduce` records an explanation.
Legacy plan introductions leave the form unspecified.
Set `performance` for the demanded or practised action and `guidance` for support.
Give the same decision a stable kebab-case `scope_id` across teaching and demands.
The analyzer matches the item ID and decision ID together.
Describe the action in `scope`.
A description alone cannot establish a match.
See the [fixture](../../helpers/fixtures/coverage.ncl) for a hypothetical prerequisite.

The owner supplies the activity, operation, exercise or check ID.
Use `locator` for a passage within the owner and `source` for a different citation.
Use `timing = "unknown"` when the order is unresolved.
Only a before-session reading deadline guarantees completion before the opening quiz.
Free text never orders events.

From `design/helpers`, call `course_coverage.load_course()` or pass exported records to `analyze(plans, intrinsic)` with the exported prerequisite array.
The result retains plans, normalized events and one demand per path.
Inspect `d.path[0]` for the triggering event and `d.path[-1]` for the requirement.
Each step retains its source and location.
Check `d.cycle` and the last step's `unresolved` flag.
Use `compare(a.at, b.at)` for order (-1, 0, 1 or None for incomparable points).
Use `earlier`, `later` and `uncertain` for supporting evidence alongside `introduction`, `preparation` and advisory `severity`.
Planned and authored evidence are evaluated separately.
