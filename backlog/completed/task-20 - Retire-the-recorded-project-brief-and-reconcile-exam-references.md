---
id: TASK-20
title: Retire the recorded project brief and reconcile exam references
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T08:31:38Z'
updated_date: '2026-12-20T08:57:31Z'
labels: []
dependencies:
  - TASK-18
  - TASK-19
references:
  - design/AGENTS.md
  - >-
    https://github.com/inno-s27-set/course/blob/a4737b215210eae62c58049b11966ddf07735115/design/assessment/final.md
  - design/assessment/exam.md
  - design/assessment/grading.md
modified_files:
  - design/AGENTS.md
  - design/README.md
  - design/assessment/assessment.md
  - design/assessment/exam.md
  - design/assessment/final.md
  - design/assessment/grading.md
  - design/course-decisions/cdr/CDR-005.md
  - design/course-decisions/cdr/CDR-008.md
  - design/curriculum/competencies.html
  - design/curriculum/competencies.toml
  - design/curriculum/overview.md
  - design/curriculum/scope-intro.template.md
  - design/curriculum/scope.md
  - design/curriculum/scope.toml
  - design/curriculum/weeks.md
  - design/delivery/gym-requirements.md
  - design/design-handoff.md
  - design/handoff.md
  - design/tools/README.md
  - design/tools/render_competencies.py
  - design/tools/render_scope.py
  - design/tools/review.template.html
  - design/tools/test_competencies.py
type: docs
ordinal: 20000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The earlier brief still supplies links and grading assumptions across course guides and generated reviews. Retiring it safely requires preserving the decision history and distinguishing provisional exam rules.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Remove final.md after preserving useful guidance and rationale. Historical references retain context and resolve to stable sources.
- [x] #2 Current guides, instructions and evidence mappings no longer present recording requirements or old thresholds as exam policy.
- [x] #3 Check incoming links, regenerate affected outputs from source and pass renderer drift checks and competency tests.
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
1. Pin historical brief citations to the last repository revision and review the successor exam, rationale and grading guidance.
2. Reconcile active assessment, schedule and competency sources with the supervised pilot, preserving existing keys and distinguishing proposed evidence from guarantees.
3. Retire the brief, regenerate reviews, audit links and run drift checks and competency tests.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Pinned earlier handoff, decision and Backlog citations to published revisions. Preserved boundary guidance in grading.md and the stable workshop key for links. Removed the five-hour take-home allowance, leaving 8.5 hours unallocated. Proposed rubric evidence cannot establish agreed passing minima.

Regenerated scope and competency reviews. Week 7 stayed unchanged. Both renderer checks and all six competency tests passed. Checked 813 local references and 20 historical design citations against Git, including anchors. Scoped whitespace checks passed. Repository-wide diff check flags unrelated pre-existing syllabus.md line 210. No required checks skipped.

Optional Markdown lint with the default rules reports long lines throughout the guides. Excluding line length, the same 14 findings occur on HEAD and in the edited documents.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Retired the recorded project brief and aligned assessment, schedules, workload and evidence with the supervised investigation and live defense. Verified generated output, links and tests. Exam weights, minimums, submission logistics, defense capacity and reassessment still need pilot or institutional confirmation.
<!-- SECTION:FINAL_SUMMARY:END -->
