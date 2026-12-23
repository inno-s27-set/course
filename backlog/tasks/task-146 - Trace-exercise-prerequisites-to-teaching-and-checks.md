---
id: TASK-146
title: Trace exercise prerequisites to teaching and checks
status: Done
assignee:
  - '@codex'
created_date: '2026-12-22T21:50:34Z'
updated_date: '2026-12-23T00:47:45Z'
labels:
  - curriculum
  - nickel
dependencies:
  - TASK-145
references:
  - design/model.md
documentation:
  - doc-6
modified_files:
  - design/AGENTS.md
  - design/README.md
  - design/model.md
  - design/helpers/README.md
  - design/helpers/render_prerequisites.py
  - design/helpers/test_prerequisites.py
  - design/curriculum/prerequisites.md
ordinal: 103000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Software can rely on FastAPI features that students never encounter. Instructors need to see which concepts, principles and operations a learner actually needs and whether instruction precedes use.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Coverage reports compare explicit requirements with scheduled lecture and lab roles and check evidence, retaining week, source, item, order and guidance.
- [x] #2 Tests distinguish missing, late and unknown coverage. Assumptions, technology presence and unscheduled proposals add no teaching credit.
- [x] #3 A FastAPI example distinguishes locating a vote handler from incidental lifespan management and traces required knowledge without a duplicate plan inventory.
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
1. Walk validated weekly teaching and check links alongside lab-owned schedules, preserving local IDs and explicit prerequisites.
2. Generate a prerequisite review with ordered evidence and distinguish incomplete mappings from reviewed gaps and late teaching.
3. Test ordering, exclusions and missing sources, document the FastAPI trace and verify generated reviews.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
The review uses lab-owned entry requirements and scheduled assumptions, with the weekly activity sequence for draft-only labs. It reuses teaching_rows for item and check validation. Checkpoints use the existing exercise directory to resolve legacy IDs. An explicit review of every week through use is required to conclude missing coverage. Late mapped practice remains visible even if earlier teaching is unknown.

Validated 11 plans. All 5 prerequisite, 30 plan and 9 lab tests passed. Both prerequisite and scope drift checks passed. Verified generated links and Week 7 OP-007 assumptions, guided practice and lack of a mapped check. No relevant checks skipped. Scoped whitespace check passed. Repository-wide git diff --check flagged unrelated existing syllabus.md line 208.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Generated an ordered prerequisite review and documented the FastAPI handler example. All 44 relevant tests and both drift checks passed. Week 6 source navigation remains unverified. Week 7 assumes OP-007 before guided practice and has no mapped check for it. The review requires the instructor checkout.
<!-- SECTION:FINAL_SUMMARY:END -->
