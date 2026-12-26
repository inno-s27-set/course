---
status: unverified
---

<!--
This file is generated. Do not edit it directly.
Edit design/assumptions/asm/prior_tool_experience.ncl or its imports instead.
Regenerate with render_assumption_records.py.
-->

# ASM:prior_tool_experience · Prior experience with course tools

Most students arrive with little experience using Python, shells, Git, SQL, networking, web applications and automated tests.

## Basis

In the 17 December 2026 competency interview, the instructor estimated what first-year students might know.
These estimates remain unverified.
When sizing required work, plan for a student who passed the previous courses but has had little independent practice.

| Area                  | Instructor estimate                                                                                                | Teaching implication                                                                                                  |
| --------------------- | ------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------- |
| Programming           | Students studied Java, object-oriented programming and data structures. Some may have relied heavily on AI agents. | Check whether students can trace unfamiliar code. Teach the Python needed to read, run and inspect supplied programs. |
| Tools                 | Most use Windows. Some have only run Java through an IDE and may have little shell experience.                     | Introduce the Linux shell, Git and VS Code from the beginning.                                                        |
| Web and networking    | Some may recognize HTML. The networking course comes next semester.                                                | Introduce the concepts each investigation needs.                                                                      |
| Databases             | Students may know what a database is. They have had no SQL course and most have never used SQLite or PostgreSQL.   | Introduce SQL before asking students to interpret query results.                                                      |
| Testing               | Students may rely on manual checks and print statements.                                                           | Teach automated tests and assertions explicitly.                                                                      |
| Computer architecture | Students have taken the course.                                                                                    | Refresh relevant concepts as needed.                                                                                  |

## Check

Ask students to run a small program, inspect a change and interpret a failing test during setup.
Ask students to change one input and rerun the test with a syntax reference.
Record where they need help and check the remaining skills before their first use.
Use the [timed exercise](../../delivery/independent-work.md#timed-exercise) to check how much practice to allow.

## Design implications

Use the results to adjust [tool instruction](../../course-decisions/cdr/evaluate_supplied_repairs.md#what-to-teach-first) within the [time available to learn tools](../../constraints/con/tool_learning_time.md).

## Evidence

No verification result recorded.
