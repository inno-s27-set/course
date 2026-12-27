# Weekly coverage reviews

Each [weekly plan](../../plans/README.md) imports its instructor judgments from the adjacent `coverage.ncl`.
Use the [coverage contracts](../coverage-types.ncl) for these records.
Keep the review cutoff, evidence stream, citation, reviewed items and limits together.
Reference [assumptions](../../assumptions/coverage.ncl) by key.
Use `entry` for justified expectations and `diagnostics` for observations.
An empty list provides no evidence of readiness.

The [prerequisite graph](../prerequisites.ncl) collects shared requirements from wiki terms and SET requirements from [competency expectations](../competencies.ncl).
It applies to every week.
Keep requirements specific to one decision with its operation, as described in the [authoring guide](../../helpers/README.md#review-preparation-before-use).

Add `teaching-evidence` to the slide, activity, operation or check that owns the action.
See the [authoring guide](../../helpers/README.md#review-preparation-before-use) for readings, quiz questions and refinements.
The [inventory](inventory.md#results-after-migration) compares the reports with the original eleven files.

An explicit `introduce` records an explanation.
Legacy plan introductions leave the form unspecified.
Set `performance` for the demanded or practised action and `guidance` for support.
Give the same decision a stable kebab-case `scope_id` across teaching, demands, justified entry and diagnostics.
The analyzer matches the item ID and decision ID together.
Describe the action in `scope`.
A description alone cannot establish a match.
See the [fixture](../../helpers/fixtures/coverage.ncl) for a hypothetical observation and entry justification.

The owner supplies the activity, operation, exercise or check ID.
Use `locator` for a passage within the owner and `source` for a different citation.
Use `timing = "unknown"` when the order is unresolved.
Only a before-session reading deadline guarantees completion before the opening quiz.
Free text never orders events.

On a review boundary, list `items` only when its status describes coverage from course start through that point for those identities and evidence type.
Only complete coverage permits a negative finding.
Record partial or unavailable coverage against affected items too.
Unscoped records remain available as notes.

From `design/helpers`, call `course_coverage.load_course()` or pass exported records to `analyze(plans, intrinsic)` with the exported prerequisite array.
The result retains plans and instructor judgments, normalized events and one demand per path.
Inspect `d.path[0]` for the triggering event and `d.path[-1]` for the requirement.
Each step retains its source and location.
Check `d.cycle` and the last step's `unresolved` flag.
Use `compare(a.at, b.at)` for order (-1, 0, 1 or None for incomparable points).
Use `earlier`, `later` and `uncertain` for supporting evidence alongside `introduction`, `preparation` and advisory `severity`.
Planned and authored evidence are evaluated separately.
