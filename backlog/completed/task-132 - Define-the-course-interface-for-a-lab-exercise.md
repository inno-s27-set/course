---
id: TASK-132
title: Define the course interface for a lab exercise
status: Done
assignee:
  - '@codex'
created_date: '2026-12-22T16:29:12Z'
updated_date: '2026-12-22T16:37:50Z'
labels:
  - curriculum
dependencies: []
references:
  - design/model.md
  - design/exercises/README.md
  - design/plans/README.md
  - labs/README.md
documentation:
  - doc-5
modified_files:
  - design/model.md
  - design/README.md
  - design/glossary.md
  - design/exercises/README.md
  - labs/README.md
ordinal: 93000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The current design splits an exercise across a reusable EX, weekly activities and a software variant. Authors need one place to describe what students practise while the lab controls the runnable implementation.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The model and example define a stable EX for one lab only, with a directory reference in the pinned lab when implemented and an explicit draft state when no implementation exists.
- [x] #2 Each EX lists only its required capabilities in concrete, checkable language. Repeated requirements are allowed without CAP IDs. Shared operations, tools and competencies remain linked.
- [x] #3 EX owns locally identified activities, decisions, support, evidence and duration estimates. Plans link and schedule exercises with a time budget. Lecture and standalone activities stay in the plan.
- [x] #4 The lab specifies the reproducible software version for each exercise, including any baseline, patches, fixtures, states and reset procedure. Shared code is allowed. Lecture and grading requirements have explicit owners outside EX where needed.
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
1. Align the design model and glossary with doc-5 while keeping legacy records readable.
2. Document exercise and plan ownership with a worked example checked against the pinned lab directory, plus implementation guidance for lab authors.
3. Verify references, generated reviews and design tests.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
The model and glossary separate EX activity ownership from scheduling and assessment. The two-repair example uses a placeholder ID to avoid deciding the Week 7 mapping before the pilot. It links OP-002, TOOL-024 and CMP-004, budgets 5 + 10 minutes and requires only observable candidate counts. The lab guide covers shared setup, versions and resets.

Verified the task-03 README at the Lab 07 pin 84ca869 and checked changed Markdown links and anchors. Five renderer drift checks, all 68 design tests, design Markdown lint and scoped git diff --check passed. No student rehearsal was attempted for this documentation task. The generated plan register stays unchanged pending reader support.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Defined the lab-specific EX interface and illustrated the distinction between a required capability, an implemented exercise and a rehearsed activity. Verified the pinned example and design checks. TASK-133 supplies the reader and scheduling syntax. TASK-131 resolves pilot identities and timing remains unverified.
<!-- SECTION:FINAL_SUMMARY:END -->
