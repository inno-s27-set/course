# Course pain points

Record a difficulty someone experienced and what it cost them.
Use a [risk](../risks/README.md) for a possible future event.
See the [setup example](../model.md#worked-example--setup-delays).

## Adding and reviewing a record

Create `pp/<key>.ncl` using a stable lowercase kebab-case key such as `setup-delays`.
Use `PP:<key>` for references and [regenerate the pages and index](../helpers/README.md#edit-a-pain-point).

- Set `status` to `reported`, `corroborated` or `disputed`.
- Identify the iteration, activity, affected group, difficulty and consequence.
  Give frequency and scale where known.
- Describe the evidence and its limits in the record itself.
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
| [PP:debugging-information](pp/debugging-information.md)                 | Students lacked information for debugging             | Previous SET         | reported |
| [PP:imprecise-questions](pp/imprecise-questions.md)                     | Theory questions were imprecise                       | Previous SET         | reported |
| [PP:limited-test-variants](pp/limited-test-variants.md)                 | The theory test offered only eight combinations       | Previous SET         | reported |
| [PP:missing-architecture-examples](pp/missing-architecture-examples.md) | Students lacked examples of documented architecture   | Software Project     | reported |
| [PP:missing-quality-test-examples](pp/missing-quality-test-examples.md) | Students lacked examples of running quality tests     | Software Project     | reported |
| [PP:nested-instructions](pp/nested-instructions.md)                     | Nested instructions were hard to read                 | Previous SET         | reported |
| [PP:node-requires-nix](pp/node-requires-nix.md)                         | Node.js worked only through Nix in the reported setup | Previous SET         | reported |
| [PP:overlooked-configuration](pp/overlooked-configuration.md)           | Students overlooked project configuration             | Previous SET         | reported |
| [PP:setup-delays](pp/setup-delays.md)                                   | Setup took too long                                   | Previous SET         | reported |
| [PP:slow-marking](pp/slow-marking.md)                                   | Marking the written final took too long               | Previous SET         | reported |
| [PP:system-understanding](pp/system-understanding.md)                   | Students struggled to understand the system           | Previous SET         | reported |
| [PP:tool-recall](pp/tool-recall.md)                                     | Students struggled to recall tool purposes            | Previous SET         | reported |
| [PP:uncovered-questions](pp/uncovered-questions.md)                     | Course materials did not cover some theory questions  | Previous SET         | reported |
| [PP:unequal-participation](pp/unequal-participation.md)                 | One partner did little beyond approving pull requests | Previous SET         | reported |
| [PP:ungrouped-poe-commands](pp/ungrouped-poe-commands.md)               | Poe help left commands ungrouped                      | Previous SET         | reported |
| [PP:wsl-performance](pp/wsl-performance.md)                             | Some programs ran slowly under WSL                    | Previous SET         | reported |

<!-- End pain-points -->

## Scope

The records above describe reported difficulties.
The exact dates, cohort sizes and frequency of these difficulties are unknown.
“Previous SET” refers to an earlier iteration whose term is unknown.
The two Software Project (SWP) records describe gaps students encountered in that project.
They cannot establish what an earlier SET cohort was taught.

We track [imprecise questions](pp/imprecise-questions.md) and [gaps in the supplied materials](pp/uncovered-questions.md) separately.
A clearly worded question can still require material students never received.

## Risk review

The [risk register](../risks/README.md) covers three concerns for which we have no documented student incident.

- **Personal file access.**
  An agent running on a laptop could delete personal files.
  Check what optional agents can reach on personal machines and whether a restricted account or VM would limit access.
- **Free agent availability.**
  Students may lack access to a free agent.
  Check whether they can complete every required step under [CON:feasibility-without-ai](../constraints/con/feasibility-without-ai.md).
- **Concurrent Nix downloads.**
  Simultaneous downloads could hit rate limits and delay setup.
  Check which downloads the lab requires and what happens if a university cache lacks a required package.

## Implications for S27

The records give no baseline for setting cutoffs.
Consider the following gaps when deciding what to measure.

- The [lab lifecycle](../labs/lifecycle.md#repository-isolation) repeats setup for each fork.
  Time first use and later starts separately.
  A working runtime alone says little about how easily students find commands or follow instructions.
  Include Windows and WSL setups in these checks.
- Distinguish a student's ability to explain configuration and diagnose a fault from having seen a worked example.
  Investigate SWP preparation with the affected cohort before attributing those gaps to SET.
- The [individual checkpoint defenses](../assessment/assessment.md#formative-checkpoint-defenses) and [exam grading guide](../assessment/grading.md#proposed-minimums) seek evidence from each student.
  The [proposed proxy exercise](pp/unequal-participation.md) assumes paired work.
  It would not establish independent reasoning on its own.
- Review quiz wording against the supplied materials and inspect which variants students actually receive.
  Shuffling a fixed bank need not change the question sets.
  The [exam pilot](../assessment/exam.md) uses an investigation and defense, so the old written exam cannot predict its grading workload.
  Time marking and defense separately.
