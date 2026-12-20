---
id: TASK-28
title: Classify SET topic outcomes by how independently students should perform them
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T16:50:03Z'
updated_date: '2026-12-20T16:58:20Z'
labels: []
dependencies: []
references:
  - design/topics
  - design/constraints.md
  - design/curriculum/swp-evidence.md
  - design/delivery/independent-work.md
documentation:
  - doc-1
modified_files:
  - design/README.md
  - design/curriculum/topic-outcomes.md
type: docs
ordinal: 28000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The topic notes mix engineering decisions, tool practice and background knowledge. Instructors need a shared view of what first-year students in different SWP roles can reasonably learn without AI before selecting course targets.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 A review covers all eleven design/topics guides plus shell, Git and debugger use, classifying specific actions as independent, guided, awareness only or deferred.
- [x] #2 Each proposed independent action has an SWP use case, a student decision, permitted support and observable evidence in Lecture Polls.
- [x] #3 The review identifies prerequisites, estimated teaching and repeated practice costs, shared exercises and cuts needed to fit 81 hours including 800 investigation minutes. Estimates needing novice trials are marked.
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
1. Compare a possible sub-competency with a topic action and evidence using the Lecture Polls vote switch.
2. Review the eleven guides, shell, Git and debugger use by level of independence. For independent actions record the SWP use, student choice, support and observable evidence.
3. Group shared exercises, estimate teaching and repeated practice against both time limits, and flag cuts and novice trials. Leave CMP decisions to TASK-29.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Separated independence from teaching role because tracing a write also supports diagnosis. Kept shared actions in the review without a single-parent hierarchy. Verified links, anchors, 14 topic rows and 14 decision rows, eight exercise totals and the 81-hour allocation. Both renderer drift checks and six competency tests passed. Design whitespace checks passed. Repository-wide diff check found unrelated whitespace in syllabus.md line 210. No novice timing trial performed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added and indexed a proposed review of all eleven topic guides plus shell, Git and debugger use with SWP cases and Lecture Polls evidence. Checked the workload arithmetic and documentation links. The estimated 710 investigation minutes leave no local margin for D or H. Trial timings with first-years before scheduling. TASK-29 retains the decision on competency records.
<!-- SECTION:FINAL_SUMMARY:END -->
