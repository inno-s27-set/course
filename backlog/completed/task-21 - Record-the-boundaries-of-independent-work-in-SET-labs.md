---
id: TASK-21
title: Record the boundaries of independent work in SET labs
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T09:41:11Z'
updated_date: '2026-12-20T09:46:58Z'
labels: []
dependencies: []
references:
  - design/constraints.md
  - design/course-decisions/cdr/CDR-003.md
  - design/assumptions.md
  - design/curriculum/overview.md
documentation:
  - doc-1
modified_files:
  - design/README.md
  - design/assessment/exam.md
  - design/assumptions.md
  - design/constraints.md
  - design/course-decisions/cdr/CDR-003.md
  - design/curriculum/competencies.html
  - design/curriculum/competencies.md
  - design/curriculum/competencies.toml
  - design/curriculum/overview.md
  - design/curriculum/scope.md
  - design/curriculum/scope.toml
  - design/delivery/reference.md
  - design/design-handoff.md
  - design/delivery/independent-work.md
ordinal: 21000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
CON-003 covers feasibility without agents, while CDR-003 leaves lab permission open. The instructor has ruled out AI during labs. First-year students may struggle with Python syntax.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Current guidance prohibits AI assistance during labs and exams and distinguishes permitted references, conventional automation and human help by setting.
- [x] #2 Required work fits an unaided manual workflow using supplied examples and syntax references. The design names how to pilot timing with novice Python users.
- [x] #3 Staff supply testable scenarios and acceptance thresholds. Students choose evidence and adapt existing checks without having to author scripts or elicit requirements.
- [x] #4 Conflicting guidance is corrected or clearly marked historical. Entry proficiency remains an assumption to check.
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
1. Separate the instructor rule from feasibility in CON-003 and align current lab, exam and review guidance.
2. Document permitted help by setting and walk through supplied Python, SQL and workload examples with syntax support.
3. Specify a novice timing pilot, verify examples and links, regenerate reviews and run design checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
CON-003 separates the ban from feasibility. Supplied checks keep diagnosis and evidence selection visible despite uneven syntax fluency. Practice still permits guided work. Reviewed current permissions and marked the earlier interview historical. Verified Python with latest and first vote fixtures, SQL with SQLite, and both TOML configurations by parsing. Added links, both renderer drift checks, six competency tests and git diff --check passed. No live workload or student timing trial was run.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Aligned lab and exam rules and regenerated both curriculum reviews. Added setting-specific help, three worked adaptations and a novice timing protocol. Syntax and fixture checks passed. Entry proficiency and timing remain unverified until the student pilot. Workload thresholds are illustrative.
<!-- SECTION:FINAL_SUMMARY:END -->
