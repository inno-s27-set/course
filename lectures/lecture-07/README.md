# Lecture 7 · Which votes count?

Run `lectures/lecture-07/build.sh` from the repository root with Nickel and Typst on PATH.
Open `lecture.pdf` for projection and `instructor.pdf` for the six timed activities.
The build regenerates both PDFs and the intermediate `lecture.json` in this directory.

Edit [lecture.ncl](lecture.ncl) for slide content, examples, instructor prompts,
and slide order within each activity. [PLAN-007](../../design/plans/plan/PLAN-007/plan.ncl)
imports the focus and prompts for the course reviews. It owns the activity order,
timing, roles, and course links. [build.ncl](build.ncl) joins the two by activity ID.
[Typst](main.typ) renders the slides and notes from the resulting JSON.
The build checks that each slide appears once and that activity minutes add up.
The plan supplies the [problem](../../design/problems/prob/PROB-003.md), outcomes,
operation and tool IDs, and the exercises that follow the lecture.
The final prediction uses the [test oracle](../../design/concepts/concept/CONCEPT-007.md).
Other concept names and principles are local teaching notes. They do not change
the plan’s coverage records.

## Rehearsal

Print slides 4, 9 and 14 for the paper activities. Pause before each reveal.
Use the [database guide](../../design/topics/database.md) for the corresponding lab example.

For a standalone SQL rehearsal, run [fixture.sql](fixture.sql) once in an empty
disposable database. It models the current view with a table. It does not connect
to the application or retain history. Use a separate writer session to simulate
the app, committing each change before refreshing the projected read-only session.

1. Run [lookup.sql](lookup.sql) and [join.sql](join.sql) before the first switch.
2. Before slide 8, run `UPDATE current_votes SET choice = 'A' WHERE poll_id = 41 AND voter_id = 8;`
   in the writer session. Repeat the lookup. Leave poll 42 alone.
3. On slides 12–13, run [count.sql](count.sql) with and without the poll filter.
4. Before slide 14, switch voter 9 with the same update using `voter_id = 9`.
   Collect predictions before rerunning the filtered count on slide 15.
5. To repeat in this fixture, run `UPDATE current_votes SET choice = 'B' WHERE poll_id = 41;`.

For the planned live demonstration, confirm both connections use the same
teaching database and adapt the example schema to its actual views. Make the
switches through the app.
