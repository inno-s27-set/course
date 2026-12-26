# Course pain points

Record a difficulty someone experienced and what it cost them.
Use a [risk](../risks/README.md) for a possible future event.
See the [setup example](../model.md#worked-example--setup-delays).

## Adding and reviewing a record

Create `pp/<key>.ncl` using a stable lowercase key with underscores.
Use `PP:<key>` for references and [regenerate the pages and index](../helpers/README.md#edit-a-pain-point).

- Set `status` to `reported`, `corroborated` or `disputed`.
- Identify the iteration, activity, affected group, difficulty and consequence.
  Give frequency and scale where known.
- Cite the dated source and describe what it establishes.
  Separate direct observations, reports and suspected causes.
  Use anonymized summaries for private evidence.

Append dated corrections or corroboration and explain any status change.
Keep the original account even if a later iteration resolves the difficulty.
Find subsequent goals, risks and decisions through the [reverse lookups](../model.md#course-review).

## Index

<!-- Pain-Points -->

<!--
This table is generated. Do not edit it directly.
Edit design/pain-points/pp/*.ncl or their imports instead.
Regenerate with render_pain_point_records.py.
-->

| ID                                                                      | Difficulty                                            | Iteration or context | Status   |
| ----------------------------------------------------------------------- | ----------------------------------------------------- | -------------------- | -------- |
| [PP:debugging_information](pp/debugging_information.md)                 | Students lacked information for debugging             | Previous SET         | reported |
| [PP:imprecise_questions](pp/imprecise_questions.md)                     | Theory questions were imprecise                       | Previous SET         | reported |
| [PP:limited_test_variants](pp/limited_test_variants.md)                 | The theory test offered only eight combinations       | Previous SET         | reported |
| [PP:missing_architecture_examples](pp/missing_architecture_examples.md) | Students lacked examples of documented architecture   | Software Project     | reported |
| [PP:missing_quality_test_examples](pp/missing_quality_test_examples.md) | Students lacked examples of running quality tests     | Software Project     | reported |
| [PP:nested_instructions](pp/nested_instructions.md)                     | Nested instructions were hard to read                 | Previous SET         | reported |
| [PP:node_requires_nix](pp/node_requires_nix.md)                         | Node.js worked only through Nix in the reported setup | Previous SET         | reported |
| [PP:overlooked_configuration](pp/overlooked_configuration.md)           | Students overlooked project configuration             | Previous SET         | reported |
| [PP:setup_delays](pp/setup_delays.md)                                   | Setup took too long                                   | Previous SET         | reported |
| [PP:slow_marking](pp/slow_marking.md)                                   | Marking the written final took too long               | Previous SET         | reported |
| [PP:system_understanding](pp/system_understanding.md)                   | Students struggled to understand the system           | Previous SET         | reported |
| [PP:tool_recall](pp/tool_recall.md)                                     | Students struggled to recall tool purposes            | Previous SET         | reported |
| [PP:uncovered_questions](pp/uncovered_questions.md)                     | Course materials did not cover some theory questions  | Previous SET         | reported |
| [PP:unequal_participation](pp/unequal_participation.md)                 | One partner did little beyond approving pull requests | Previous SET         | reported |
| [PP:ungrouped_poe_commands](pp/ungrouped_poe_commands.md)               | Poe help left commands ungrouped                      | Previous SET         | reported |
| [PP:wsl_performance](pp/wsl_performance.md)                             | Some programs ran slowly under WSL                    | Previous SET         | reported |

<!-- End pain-points -->

## Source and scope

The accounts cite the “Pain points” section of the S27 planning notes reviewed on 2026-12-21 (see TASK-87 for the local source).
Entry numbers and heading lines refer to that snapshot.
Use the slug in the index when linking to an account.
The notes give no author for individual reports, event dates, cohort sizes or sampling method.
“Previous SET” follows the retrospective framing of TASK-87.
The notes do not establish the term or identify which claims came directly from students.
The two Software Project (SWP) reports describe gaps students encountered there.
They cannot establish what an earlier SET cohort was taught.

Entry 12 at line 512 covers both [imprecise questions](pp/imprecise_questions.md) and [gaps in the supplied materials](pp/uncovered_questions.md).
A precise question can still require material students never received.

## Risk review

The [risk register](../risks/README.md) covers three further entries.
The notes use entry 17 twice, first for [slow programs under WSL](pp/wsl_performance.md) at line 559 and again for possible download limits at line 567.
None of the following three entries documents an incident affecting a student.

- **Personal file access (entry 02 at line 423).**
  An agent running on a laptop could delete personal files.
  The notes propose a separate local account with restricted access or running only on a VM.
  VM access itself may be unavailable.
  Check what optional agents can reach on personal machines.
- **Free agent availability (entry 03 at line 434).**
  The notes assert that no free agent was available, without a date, service inventory or report of a blocked activity.
  They propose hosting a model or recommending paid access through Selectel or Kimi Code.
  Check whether students without access can complete every required step under [CON:feasibility_without_ai](../constraints/con/feasibility_without_ai.md).
  That requirement leaves the safety of optional use open.
- **Concurrent Nix downloads (entry 17 at line 567).**
  Concurrent Nix downloads could hit rate limits and delay setup.
  The notes mention nixpkgs but supply no failed request or outage report.
  They propose a university VM cache configured as a substituter in student flakes.
  Check which downloads the lab actually requires and what happens on a cache miss.

## Implications for S27

For TASK-88, consider whether students lose practice time to setup, cannot diagnose unexpected behavior independently or cannot choose tools for a purpose.
The retrospective supplies no baseline for setting cutoffs.
The targets elsewhere in the planning notes are proposals.
Review the following gaps when deciding what to measure.

- The [lab lifecycle](../labs/lifecycle.md#repository-isolation) repeats setup for each fork.
  Time first use and later starts separately.
  A working runtime alone says little about how easily students find commands or follow instructions.
  The notes explicitly reject a Windows and WSL ban.
- Distinguish a student's ability to explain configuration and diagnose a fault from having seen a worked example.
  Investigate SWP preparation with the affected cohort before attributing those gaps to SET.
- The [individual practical checks](../assessment/assessment.md#formative-practical-checks) and [exam grading guide](../assessment/grading.md#proposed-minimums) seek evidence from each student.
  The old proxy exercise assumes paired work.
  It would not establish independent reasoning on its own.
- Review quiz wording against the supplied materials and inspect which variants students actually receive.
  Shuffling a fixed bank need not change the question sets.
  The [exam pilot](../assessment/exam.md) uses an investigation and defense, so the old written exam cannot predict its grading workload.
  Time marking and defense separately.
