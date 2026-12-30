# Instructor views comparison before retirement

On 30 December 2026 the old reports and the [instructor views](../../views/README.md) were both available at course revision `8808dc951bf5fe4790ae6424a3b164bcc2c9a3e4`.
Both builds used labs `6353c89b6acd472c835fecbf1924a755af161e8e`, lectures `75a3e314ec3ef1884c41e2cb30b7a05fc1595d64` and assessment `af15d9555476ab5207cbb9399b4803d4d5619318`.
This is a historical comparison for TASK-304.16.
Use the live reports for current numbers.

## What survived the change

Each row gives the counts shared by the old evidence and the replacement at the same revision.
The [export tests](../../helpers/tests/test_explorer_export.py) compare the ordered event stream, exact actions and levels, guidance, requirement paths, opportunity IDs and assessment judgments.
The [publication tests](../../helpers/tests/test_public_views.py) compare the embedded snapshot with a fresh export and check all professional mappings and background claims.

| Week | Events | Level events | Guided | Independent | Background | Mapped roles | Linked minutes | Tools | Checks | Exercise findings | Unknown paths / all |
| ---: | -----: | -----------: | -----: | ----------: | ---------: | -----------: | -------------: | ----: | -----: | ----------------: | ------------------: |
|    1 |     75 |           24 |     52 |           0 |          1 |           44 |            270 |     5 |      3 |                 1 |             58 / 58 |
|    2 |     80 |           43 |     57 |           3 |          1 |           49 |            190 |     5 |      9 |                 8 |             64 / 64 |
|    3 |     76 |           41 |     56 |           4 |          2 |           37 |            190 |     2 |      9 |                 5 |             74 / 74 |
|    4 |     43 |           20 |     32 |           4 |          2 |           28 |            100 |     3 |      7 |                 5 |             51 / 51 |
|    5 |     14 |            1 |      1 |           3 |          1 |            7 |              0 |     4 |      5 |                 0 |             10 / 10 |
|    6 |     12 |            1 |      0 |           5 |          1 |            6 |              0 |     2 |      5 |                 0 |               8 / 8 |
|    7 |     82 |           43 |     44 |          11 |          2 |           52 |            190 |     2 |     10 |                10 |             71 / 71 |
|    8 |     11 |            0 |      0 |           3 |          2 |            6 |              0 |     2 |      5 |                 0 |               7 / 9 |
|    9 |     11 |            2 |      0 |           5 |          3 |            8 |              0 |     2 |      5 |                 0 |               8 / 8 |
|   10 |     16 |            3 |      0 |           4 |          2 |           11 |              0 |     4 |      5 |                 0 |               8 / 8 |
|   11 |      2 |            0 |      0 |           0 |          2 |            0 |              0 |     0 |      0 |                 0 |               2 / 2 |

- **Events** include 178 occurrences whose item is an exact level among 422 events.
  A tool event can also cite a level.
  Counting that field again would inflate the level count.
  Guidance was unknown on 138 events.
  The 19 background claims supply context only.
- **Mapped roles** are unique week, item and role triples.
  I compared all four columns of the old topic table with the snapshot.
  Both gave the same 248 triples.
  Of 1,060 rows, 906 contained only unknowns.
  The explorer reconstructs them on request and includes Week 11, which had no mapped roles and was omitted.
  All 61 topic membership links survive.
  An item in two topics retains one timeline.
  No week declared a reviewed item.
  A fixture changes just that scope and confirms an absent role becomes a reviewed gap while positive roles stay mapped.
- **Linked minutes** count timed activities with explicit introduction or practice once each, totaling 940.
  The old table omitted Week 11.
  Zero linked minutes can coexist with a full session.
  The [workload review](../../views/workload.md) accounts for 48 contact hours, 20 setup and catch-up hours, 4.5 quiz review hours and 8.5 hours in reserve.
- **Tools** count distinct weekly tools in the teaching schedule.
  The first exposures, repeat uses and individual occurrences agree across the two tool reviews.
  The explorer also includes Software Project expectations.
  For instance GitHub appears there in Week 1, while [teaching evidence](../../views/tools.md#week-2) first records it in Week 2.
- **Checks** count 45 quiz questions, 11 practice checks and seven samples once each.
  The 92 check events include multiple targets.
  The 159 old catalogue cards correspond to 96 public catalogue records and 63 checks.
  The 101 professional mappings and 242 progression rows retain their records.
  Week keys resolve to plan IDs.
- **Preparation** retains 29 exercise findings and 363 demand paths, with two OK paths in Week 8 and 361 unknown.
  There are no verified exercise gaps.
  The four uncatalogued requirements in the old demand and event catalogue become five unresolved records when background-only claims are included.
  The [readiness review](../../views/readiness.md) retains all eleven input digests.
  All plans are drafts and all staff judgments and timed walkthroughs remain unknown.

## Reading checks

The [search tests](../../helpers/explorer/search.test.mjs), [path tests](../../helpers/explorer/paths.test.mjs) and [review walkthrough](../../helpers/explorer/review.test.mjs) open the file in offline Chromium.
They exercise keyboard selection, history, focus and checkout-relative sources.

- [Week 3 storage](../../plans/plan/PLAN-03/evidence.md) shows guided application of a named volume.
  Visible labels supply help.
  The 74 incomplete paths cannot establish independent preparation.
- [Week 4 loopback](../../views/progression.md#loopback-address) requires application, offers guided explanation and samples guided recognition.
  These are three different actions.
- [Week 7 vote change](../../plans/plan/PLAN-07/activities.md) asks for a prediction and capture of the switch.
  The inspect activity includes independent intermediate psql practice.
  The pgAdmin demonstration earns no student practice.
- [Week 5](../../views/readiness.md#week-5) has five quiz questions and four incomplete exercise checkpoints.
  Question two needs target review.
  Exercise one has no reviewed preparation path.
- [Weeks 10 and 11](../../views/assessment.md#individual-exam) link a supervised investigation to a defense of the frozen submission.
  The explorer shows explicit sequence and uncertain event order.
  The exam remains separate from the five Week 10 quiz questions.
  No Week 11 scheduled check ID represents a defense result.

## Heading and guidance inventory

The names below refer to the pinned snapshot.
Repeated headings follow the same rule for every item or week.
The retirement owner must carry forward the indicated authored material before removing its source.

| Former page and headings                                                                                                                                                                                                       | Destination or disposition                                                                                                                                                                                                                                                                        |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `coverage.md` · Preparation before use, Lifecycle, Locations                                                                                                                                                                   | Keep the role definitions, assigned reading deadline, outside-class work and exam versus Software Project distinction in the [model](../../model.md) and [preparation rules](../../views/preparation.md#how-to-read-the-findings).                                                                |
| Findings, Catalogue, Evidence by item, Item 1–146, Assumed background, PLAN-01–11                                                                                                                                              | [Preparation](../../views/preparation.md) gives paths and introduction warnings. Search the [explorer](../../views/explorer.html) by item for milestones, guidance and later uses. Weekly evidence gives entry claims. Retire ordinal anchors and the duplicated planned and authored empty rows. |
| `plans/review.md` · Weekly planning review and Week 1–11                                                                                                                                                                       | [Readiness](../../views/readiness.md) retains the input revision, gaps, build and rehearsal status by week. [Checks](../../checks.md) owns procedures.                                                                                                                                            |
| `scope.md` and its introduction template · SET scope review, Decisions for review                                                                                                                                              | [Overview](../overview.md) owns rationale, limits on administration and architecture and outstanding decisions. Retain deployment rehearsal, cold builds, staging lookup and contingency cuts with delivery guidance.                                                                             |
| Student and staff time, How to read the weekly checks, Week 1–11                                                                                                                                                               | [Workload](../../views/workload.md), [schedule](../../views/schedule.md) and weekly plans. Preserve reporting estimates and fading hints. Use [assessment policy](../../assessment/assessment.md) for checks, roster, deadlines, grading, outages and feedback.                                   |
| `weeks.md` · Eleven-session teaching plan, Weekly plan                                                                                                                                                                         | Replace the earlier order with the schedule. Preserve scenario and changed-case examples as proposals, including the Week 5 access case cited by line number.                                                                                                                                     |
| Lab 0 and the first meeting, Proposed preparation checklist, Lecture 1 opening demonstration, Week 1 instructor procedure                                                                                                      | Keep together beside [Week 1](../../plans/plan/PLAN-01/README.md), including installation failures and the proposed 15-minute demonstration.                                                                                                                                                      |
| Investigation structure, Practice budget, Timing assumptions, Dependencies to check                                                                                                                                            | Retain independent starting states, reset rules, the 800-minute split and cuts, cold-start and CI checks, exam rehearsal, deployment and checker boundaries with [delivery](../../delivery/reference.md) and workload guidance.                                                                   |
| Proposed three-period pilot, Check your understanding                                                                                                                                                                          | Preserve the staffing trial and questions as proposals. The two-check policy governs until a decision changes it.                                                                                                                                                                                 |
| Week 7 example to pilot, Student opening prompt, Inspect the votes, Trace the first discrepancy, Verify the first repair, Test the hypothesis about the remaining discrepancy, Verify the second repair, Optional history join | Keep the staged investigation and both checkpoints with the [Week 7 pilot](../week-7.md). Keep it distinct from the scheduled exercise and local replay.                                                                                                                                          |
| `prerequisites.md` · Exercise prerequisites                                                                                                                                                                                    | [Preparation](../../views/preparation.md) retains entry versus step order, sibling exercise limits, earlier and later opportunities and review scope.                                                                                                                                             |
| `progression.md` · Course progression, Knowledge, Indicator progression, Scheduled occurrences, Preparation to review, Unresolved mappings                                                                                     | [Progression](../../views/progression.md) gives exact actions and levels. Follow weekly evidence and preparation for individual occurrences, unresolved mappings and ordering.                                                                                                                    |
| `tools.md` · Planned tool exposure, Weekly summary, Practice checks and tool-free evidence, Checks and prerequisites, Tool matrix, Evidence and all 18 tool headings                                                           | [Tools](../../views/tools.md) gives weekly exposure and operation evidence. Preserve tool-free checks and warnings. Use tool search for the individual timeline.                                                                                                                                  |
| `topic-coverage.md` · Topic coverage by week, Activity time, all ten topic headings and Other learning items                                                                                                                   | Keep the linked-minute measure from the table above available alongside the schedule. Use topic filters and unfiltered ID search for items outside topics.                                                                                                                                        |
| `competencies.html` · Exit competencies and all 159 card headings                                                                                                                                                              | Use the explorer for CMP targets, problems, pilot, activity minutes, status, evidence and gaps. Keep the earlier counting pilot and 2026 assignment limits with [project evidence](../swp-evidence.md) and the Week 7 pilot. [Exam policy](../../assessment/exam.md) governs individual evidence. |

## Link and publication checks

The root README, design Markdown and HTML, rendered template destinations and the two pinned consumers yielded 1,696 distinct local targets and fragments with no missing destination at this revision.
All 653 explorer entity sources resolved.
The legacy HTML card fragments also resolved.
The following references would break on removal without migration.

- The pinned Week 7 lecture links to the topic table.
  The pinned practical check guide links to both repair headings in the earlier teaching plan.
  Keep working routes for the lecture and assessment owners until their pins move.
- Update the Nickel sources for the workload constraint, Lecture Polls decision, cohort attainment threshold and PLAN-05 background claim, including its `#L78` reference.
  Regenerate their outputs.
  Check templates relative to their output locations.
- Update the scope, weekly intent, readiness, progression, tools, assessment, preparation and workload renderers and their generated pages.
  Recheck the plan lecture, topic, validation and view tests and the readiness, tool and workload tests.
  Keep the shared exercise trace and catalogue model.
  Historical reviews may identify earlier files by name.
  Active review tasks need live links.

I ran schedule validation and drift checks for both generations of reports.
Two Python hash seeds produced identical snapshots and both rebuilt the checked-in HTML byte for byte.
The publication test marks private quiz fields before rendering the weekly pages, briefs, reviews, student revision and snapshot.
It compares the entire embedded JSON with that marked-input export.
Public lab teaching prompts remain visible by design.
Private input text and comparison files stay outside this review.

## Remaining consumers

The [Week 7 lecture](../../../lectures/lecture-07/README.md) still uses the [topic route](../topic-coverage.md).
The lecture maintainers can link to the [explorer instructions](../../views/README.md#search-across-weeks-offline) when changing that pin.
The [practical check guide](../../../assessment/practical-checks.md) still uses the [first](../weeks.md#verify-the-first-repair) and [second](../weeks.md#verify-the-second-repair) repair anchors.
The assessment maintainers can switch to the [first](../week-7.md#verify-the-first-repair) and [second](../week-7.md#verify-the-second-repair) pilot checkpoints when changing their pin.
Remove each compatibility page only after checking its replacement in the pinned checkout.

The [Week 5 scenario](../scenarios.md#weekly-plan), [Week 1 setup](../../plans/plan/PLAN-01/setup.md), [rehearsal guidance](../../delivery/rehearsal.md) and [linked teaching minutes](../../views/schedule.md#linked-teaching-minutes) now have permanent destinations.
The Week 5 citation change updates its input revision.
It leaves scheduled operations unchanged.

## After retirement

The [aggregate comparison](../../helpers/README.md#compare-course-evidence) still counts 422 events and 363 paths.
The changed Week 5 citation affects the preparation and findings fingerprints.
Restoring just that citation in memory reproduced every evidence fingerprint at `56e267b`.
Only the rendered report fingerprint then differed because it now covers the schedule and current progression view.
The [schedule](../../views/schedule.md#linked-teaching-minutes) preserves 940 linked minutes.
The [policy](../../assessment/assessment.md) changed only the destinations of its Week 7 links.
The [student revision page](../../revision.md) was unchanged.
