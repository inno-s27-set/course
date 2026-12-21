---
id: TASK-16
title: Adapt the SET teaching plan and assessment examples to Lecture Polls
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T08:16:27Z'
updated_date: '2026-12-21T06:21:10Z'
labels: []
dependencies:
  - TASK-22
references:
  - design/course-decisions/cdr/CDR-002.md
  - design/curriculum/weeks.md
  - design/assessment/exam.md
  - >-
    https://github.com/inno-s27-set/lecture-polls/blob/main/docs/quality-requirements/QR-001.md
  - >-
    https://github.com/inno-s27-set/lecture-polls/blob/main/backlog/tasks/task-1%20-%20Document-ISO-25010-quality-requirements-and-checks-for-Lecture-Polls.md
documentation:
  - doc-1
modified_files:
  - design/AGENTS.md
  - design/README.md
  - design/assessment/assessment.md
  - design/course-decisions/cdr/CDR-001.md
  - design/course-decisions/cdr/CDR-003.md
  - design/curriculum/competencies.html
  - design/curriculum/competencies.toml
  - design/curriculum/overview.md
  - design/curriculum/scope-intro.template.md
  - design/curriculum/scope.md
  - design/curriculum/topic-coverage.md
  - design/curriculum/weeks.md
  - design/delivery/collaboration.md
  - design/delivery/reference.md
  - design/design-handoff.md
  - design/exercises/README.md
  - design/exercises/ex/EX-001.md
  - design/glossary.md
  - design/handoff.md
  - design/helpers/README.md
  - design/helpers/render_scope.py
  - design/helpers/review.template.html
  - design/model.md
  - design/operations/op/OP-005.md
  - design/operations/op/OP-006.md
  - design/operations/op/OP-007.md
  - design/operations/op/OP-008.md
  - design/operations/op/OP-009.md
  - design/operations/op/OP-010.md
  - design/principles/prin/PRIN-002.md
  - design/problems/README.md
  - design/problems/prob/PROB-001.md
  - design/software/sw/SW-001.md
  - design/tools/tool/TOOL-005.md
  - design/tools/tool/TOOL-006.md
  - design/topics/architecture.md
  - design/topics/backend.md
  - design/topics/browser.md
  - design/topics/containers.md
  - design/topics/database.md
  - design/topics/integration.md
  - design/topics/observability.md
  - design/topics/quality.md
  - design/topics/security.md
  - design/topics/testing.md
  - design/weeks/README.md
  - design/weeks/WEEK-01/README.md
  - design/weeks/WEEK-01/plan.toml
  - design/weeks/WEEK-02/README.md
  - design/weeks/WEEK-02/plan.toml
  - design/weeks/WEEK-03/README.md
  - design/weeks/WEEK-03/plan.toml
  - design/weeks/WEEK-05/README.md
  - design/weeks/WEEK-05/plan.toml
  - design/weeks/WEEK-06/README.md
  - design/weeks/WEEK-06/plan.toml
  - design/weeks/WEEK-07/README.md
  - design/weeks/WEEK-07/plan.toml
  - design/weeks/WEEK-08/README.md
  - design/weeks/WEEK-08/plan.toml
  - design/weeks/WEEK-09/README.md
  - design/weeks/WEEK-09/plan.toml
  - syllabus.md
type: docs
ordinal: 16000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
CDR-002 selects Lecture Polls for the pilot, but instructors following the detailed schedule still encounter Debugging Gym workflows and workload estimates. They need a coherent teaching sequence for the voting rules and the individual investigation exam.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The teaching plan and generated scope progress from Python voting rules to tracing a changed vote through HTTP and SQL, then to an unfamiliar incident and live defense.
- [x] #2 Practice and assessment examples identify observable evidence for the latest-choice rule, including a wrong tally that preserves the total vote count.
- [x] #3 The plan identifies which timing and workload estimates need a new pilot and confines Debugging Gym to alternative or historical material.
- [x] #4 The proposed sequence budgets adaptation, investigation, resets and verification within 800 minutes across labs 2–9 and identifies what to defer if novice timings exceed the budget.
- [x] #5 For the TASK-25 pilot, introduce debugger practice before the first lab 5 visit. Each lab offers eligible checkpoints for investigation (2–4), debugger use (5–6) or evaluation (7–9), with published questions and staff follow-ups and hints.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [x] #1 All acceptance criteria are verified and subtasks completed.
- [x] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [x] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [x] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. Align examples and weekly sources with the Lecture Polls specification. Preserve historical studies.
2. Align assessment, checkpoint prompts and practice budgets.
3. Regenerate reviews and verify mappings, links and remaining references.

4. Review the pilot for answer leakage, discriminating assessment cases, runnable checkpoint instructions and consistency with the time budget. Regenerate and verify the affected reviews.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
The working trace precedes the filter and tally faults so novice difficulty can be separated from a product defect. The two independent data sets preserve partial credit. The new schedule reserves 115/380/80/225 minutes for adaptation, investigation, reset and verification. Keep the three-period trial separate from the current two-check baseline and retain the historical simulation only as background. All 30 design tests, three renderer drift checks, design links and anchors, eight lab budgets and four simulated patch combinations passed. No live pilot is possible with a specification alone.

Review separated the unaided trace from the staff solution, required live breakpoint choice on changed requests and added a timed comparison before the exam. A reverse switch distinguishes latest from alphabetically greatest without changing the 40/40/10 allocation. The timeout exercise now uses a client-recorded ID. All 30 design tests, three drift checks, local Markdown links and eight budget rows passed. Simulated technical scores for neither repair, filter only, tally only, both and greatest-choice with filter were 0, 40, 40, 90 and 50.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Aligned the weekly plans, generated reviews and assessment with Lecture Polls. Verified the 800-minute budget, all eight checkpoints and five simulated scoring variants. All 30 tests and three drift checks passed. Live validation still needs a runnable application, novice timing trials and the TASK-25 staffing pilot.
<!-- SECTION:FINAL_SUMMARY:END -->
