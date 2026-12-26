# Course pain points

Record a difficulty someone experienced and what it cost them.
Use a [risk](../risks/README.md) for a possible future event.
See the [setup example](../model.md#worked-example--setup-delays).

## Adding and reviewing a record

Create `pp/PP-NNN.md` using the next number after the highest issued, starting at 001.
Keep the ID permanently and update the index link, title, iteration and status whenever they change.

- Set `status` in frontmatter to `reported`, `corroborated` or `disputed`.
- Identify the iteration, activity, affected group, difficulty and consequence.
  Give frequency and scale where known.
- Cite the dated source and describe what it establishes.
  Separate direct observations, reports and suspected causes.
  Use anonymized summaries for private evidence.

Append dated corrections or corroboration and explain any status change.
Keep the original account even if a later iteration resolves the difficulty.
Find subsequent goals, risks and decisions through the [reverse lookups](../model.md#course-review).

## Index

| ID                     | Difficulty                                            | Iteration or context | Status   |
| ---------------------- | ----------------------------------------------------- | -------------------- | -------- |
| [PP-001](pp/PP-001.md) | Setup took too long                                   | Previous SET         | reported |
| [PP-002](pp/PP-002.md) | Students lacked information for debugging             | Previous SET         | reported |
| [PP-003](pp/PP-003.md) | Students struggled to understand the system           | Previous SET         | reported |
| [PP-004](pp/PP-004.md) | Students lacked examples of running quality tests     | Software Project     | reported |
| [PP-005](pp/PP-005.md) | Students lacked examples of documented architecture   | Software Project     | reported |
| [PP-006](pp/PP-006.md) | Node.js worked only through Nix in the reported setup | Previous SET         | reported |
| [PP-007](pp/PP-007.md) | Poe help left commands ungrouped                      | Previous SET         | reported |
| [PP-008](pp/PP-008.md) | One partner did little beyond approving pull requests | Previous SET         | reported |
| [PP-009](pp/PP-009.md) | Nested instructions were hard to read                 | Previous SET         | reported |
| [PP-010](pp/PP-010.md) | Theory questions were imprecise                       | Previous SET         | reported |
| [PP-011](pp/PP-011.md) | Course materials did not cover some theory questions  | Previous SET         | reported |
| [PP-012](pp/PP-012.md) | The theory test offered only eight combinations       | Previous SET         | reported |
| [PP-013](pp/PP-013.md) | Students overlooked project configuration             | Previous SET         | reported |
| [PP-014](pp/PP-014.md) | Marking the written final took too long               | Previous SET         | reported |
| [PP-015](pp/PP-015.md) | Students struggled to recall tool purposes            | Previous SET         | reported |
| [PP-016](pp/PP-016.md) | Some programs ran slowly under WSL                    | Previous SET         | reported |

## Source and scope

The S27 planning notes in `external/main.md`, under “Pain points”, were reviewed on 2026-12-21.
The source is local to the planning checkout.
The records preserve its claims and proposals for readers without that file.
The notes give no author for individual reports, event dates, cohort sizes or sampling method.
“Previous SET” follows the retrospective framing of TASK-87.
The notes do not establish the term or identify which claims came directly from students.
The two Software Project (SWP) reports describe gaps students encountered there.
They cannot establish what an earlier SET cohort was taught.

The source IDs below belong to the notes.
Use the three-digit IDs above for design links.
Source PP-12 describes two problems that require different checks.
A precise question can still require material students never received.

| Source ID | Heading line | Topic                   | Record or disposition                               |
| --------- | ------------ | ----------------------- | --------------------------------------------------- |
| PP-01     | 415          | Setup                   | [PP-001](pp/PP-001.md)                              |
| PP-02     | 423          | Laptop files            | [Possible deletion of personal files](#risk-review) |
| PP-03     | 434          | Free agent              | [Unverified access to a free agent](#risk-review)   |
| PP-04     | 443          | Debugging               | [PP-002](pp/PP-002.md)                              |
| PP-05     | 451          | System understanding    | [PP-003](pp/PP-003.md)                              |
| PP-06     | 460          | Quality tests           | [PP-004](pp/PP-004.md)                              |
| PP-07     | 468          | Architecture and ADRs   | [PP-005](pp/PP-005.md)                              |
| PP-08     | 477          | Node.js                 | [PP-006](pp/PP-006.md)                              |
| PP-09     | 486          | Poe help                | [PP-007](pp/PP-007.md)                              |
| PP-10     | 494          | Pair participation      | [PP-008](pp/PP-008.md)                              |
| PP-11     | 504          | Nested documentation    | [PP-009](pp/PP-009.md)                              |
| PP-12     | 512          | Theory question quality | [PP-010](pp/PP-010.md), [PP-011](pp/PP-011.md)      |
| PP-13     | 520          | Test variants           | [PP-012](pp/PP-012.md)                              |
| PP-14     | 528          | Configuration           | [PP-013](pp/PP-013.md)                              |
| PP-15     | 536          | Marking time            | [PP-014](pp/PP-014.md)                              |
| PP-16     | 547          | Tool recall             | [PP-015](pp/PP-015.md)                              |
| PP-17     | 559          | WSL performance         | [PP-016](pp/PP-016.md)                              |
| PP-17     | 567          | Nix downloads           | [Possible Nix download limits](#risk-review)        |

## Risk review

Carry these source entries into TASK-89.
None documents an incident affecting a student.

- **PP-02, line 423.**
  An agent running on a laptop could delete personal files.
  The notes propose a separate local account with restricted access or running only on a VM.
  VM access itself may be unavailable.
  Check what optional agents can reach on personal machines.
- **PP-03, line 434.**
  The notes assert that no free agent was available, without a date, service inventory or report of a blocked activity.
  They propose hosting a model or recommending paid access through Selectel or Kimi Code.
  Check whether students without access can complete every required step under [CON:feasibility_without_ai](../constraints/con/feasibility_without_ai.md).
  That requirement leaves the safety of optional use open.
- **PP-17, line 567.**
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
  The notes explicitly reject a Windows and WSL ban at line 590.
- Distinguish a student's ability to explain configuration and diagnose a fault from having seen a worked example.
  Investigate SWP preparation with the affected cohort before attributing those gaps to SET.
- The [individual practical checks](../assessment/assessment.md#formative-practical-checks) and [exam grading guide](../assessment/grading.md#proposed-minimums) seek evidence from each student.
  The old proxy exercise assumes paired work.
  It would not establish independent reasoning on its own.
- Review quiz wording against the supplied materials and inspect which variants students actually receive.
  Shuffling a fixed bank need not change the question sets.
  The [exam pilot](../assessment/exam.md) uses an investigation and defense, so the old written exam cannot predict its grading workload.
  Time marking and defense separately.
