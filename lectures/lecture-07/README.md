# Lecture 7 · Which votes count?

Run `lectures/lecture-07/build.sh` from the repository root with Nickel and Typst on PATH.
Open `lecture.pdf` for projection and `instructor.pdf` for the six timed activities.
The build regenerates both PDFs and the intermediate `lecture.json` in this directory.

Edit [lecture.ncl](lecture.ncl) for slide content, examples, instructor prompts, and slide order within each activity.
Edit [session.ncl](session.ncl) for the activity order, timing, roles and prerequisites.
Run `nickel export session.ncl` in this directory to inspect the lecture without the private labs.
Each activity uses named registry bindings for its [weekly outcomes](../../design/plans/plan/PLAN-07/outcomes.ncl). [build.ncl](build.ncl) reads the exercise IDs from the lab and adds slide sections to the aligned activities for the deck.
[Typst](main.typ) renders the slides and notes from the resulting JSON.
The build checks that each slide appears once and that activity minutes add up.

## Slide coverage

In [lecture.ncl](lecture.ncl), give each slide a `coverage` record.
Use `subject` for what students encounter, `method` for how they encounter it and `level` for the intended Bloom level.
A demonstration can model analysis.
Its level alone says nothing about student independence or assessment.

Use `teaching` for slide learning items and roles, and `boppps` for the slide’s phase (`Bridge`, `Objective`, `Pre-assessment`, `Participatory`, `Post-assessment`, `Summary`; contract in `design/contracts.ncl`). Every slide declares its phase; slides that teach no registry item yet say so with an explicit empty `teaching` (framing slides: bridge, objectives, pre-assessment, post-assessment, summary).
In `session.ncl`, list each activity’s expected `operations` in order with their tools and learning requirements.
A slide can also explain a `connection` or compare alternatives in a `tradeoff`.
The storage slide uses the same tradeoff text for projection and metadata.

[coverage.ncl](coverage.ncl) follows each section’s slide order and retains each slide ID, method and level in the plan.
`session.ncl` also derives the ordered top-level `slides` list (slide ID, its `teaching`, and its `boppps` phase) from the same entries, so concept-to-slide tracking is available without the deck.
It merges repeated item roles within each activity.
When the role changes within an activity — the post-assessment is worked independently while the guided predictions carry the `guided` slide links — record the learning links on the individual operations.
The session derives demonstrated tools from operations with the `introduce` role.
Only explicit teaching links contribute to the [course coverage report](../../design/curriculum/topic-coverage.md).
The predictions are guided practice and the post-assessment is an ungraded individual check.
They add no graded check.

The 90 minutes follow BOPPPS within the six existing activities: Bridge (slide 1), Objective (2), Pre-assessment — ungraded, answers withheld (3), Participatory (4–20: identify by composite key, separate history from current choices, inspect stored rows in pgAdmin, group within one poll, judge per-choice oracles and trace divergence), Post-assessment on an unseen switch-back case worked alone (21), Summary chain previewing Lab 7 evidence (22).

## Rehearsal

Print slides 3, 6, 8, 17 and 21 for the paper activities.
Pause before each reveal.
Use the [database guide](../../design/plans/database.md) for the corresponding lab example.

For a standalone SQL rehearsal, run [fixture.sql](fixture.sql) once in an empty disposable database.
It models the current view with a table.
It does not connect to the application or retain history.
Use a separate writer session to simulate the app, committing each change before refreshing the projected read-only session.

1. Run [lookup.sql](lookup.sql) and [join.sql](join.sql) before the first switch.
2. Before slide 13, run `UPDATE current_votes SET choice = 'A' WHERE poll_id = 41 AND voter_id = 8;` in the writer session.
   Repeat the lookup.
   Leave poll 42 alone.
3. On slides 14–15, run [count.sql](count.sql) with and without the poll filter.
4. Before slide 17, switch voter 9 with the same update using `voter_id = 9`.
   Collect predictions before rerunning the filtered count on slide 18.
   Before the post-assessment on slide 21, switch voter 9 back to B; do not reveal that the reported 1/1 is now correct until answers are committed.
5. To repeat in this fixture, run `UPDATE current_votes SET choice = 'B' WHERE poll_id = 41;`.

For the planned live demonstration, confirm both connections use the same teaching database and adapt the example schema to its actual views.
Make the switches through the app.
