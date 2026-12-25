# Weekly coverage reviews

Add one optional `PLAN-NN.ncl` here per reviewed week.
The loader applies [the contract](../coverage.ncl) to each file.
Use the seven arrays in the [example](../../helpers/fixtures/coverage.ncl) and the [model](../../model.md).
Use registry identities from `import "../../registry.ncl"`.
Every point must belong to the file's plan.
Intrinsic edges apply across the whole course.

Use optional `events` for explicit teaching, practice, assumptions and checks.
For example, a hypothetical authored explanation could look like this.

```nickel
events = [{
  at = { plan = "PLAN-04", location = "lab", exercise = "EX-02",
         activity = "probe", operation = 1, anchor = "Port diagram" },
  evidence = "authored", item = r.concepts.published_port.id,
  role = "introduce", source = "Probe instructions, port diagram",
}],
```

An explicit `introduce` records an explanation.
Legacy plan introductions leave the form unspecified.
Set `performance` for the demanded or practised action and `guidance` for support.
Use identical `scope` strings to match specific decisions and justified entry expectations.
Diagnostics stay separate.

An activity uses its local ID and, in labs, its exercise ID.
Operations start at one.
Use `check` for a scheduled check ID.
Cite additional authored prompts by source and anchor.
For deadlines and checks outside activities, set `timing` to `before_session`, `before_lecture`, `quiz_start`, `before_lab`, `entry` (with exercise) or `week_end`.
Use `unknown` for unresolved timing.
Only a before-session deadline guarantees completion before the opening quiz.
Free text never orders events.
A reading's completion point identifies the deadline, which can also be a scheduled activity or operation.

On a review boundary, list `items` only when its status describes coverage from course start through that point for those identities and evidence type.
Only complete coverage permits a negative finding.
Record partial or unavailable coverage against affected items too.
Unscoped records remain available as notes.

From `design/helpers`, call `course_coverage.load_course()` or pass exported records to `analyze(plans, reviews)` with reviews keyed by plan ID.
The result retains plans and raw reviews, normalized events and one demand per path.
Inspect `d.path[0]` for the triggering event and `d.path[-1]` for the requirement.
Each step retains its source and location.
Check `d.cycle` and the last step's `unresolved` flag.
Use `compare(a.at, b.at)` for order (-1, 0, 1 or None for incomparable points).
Use `earlier`, `later` and `uncertain` for supporting evidence alongside `introduction`, `preparation` and advisory `severity`.
Planned and authored evidence are evaluated separately.
