---
id: TASK-15
title: Map the generated SET competency catalogue to CMP identifiers
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T08:10:55Z'
updated_date: '2026-12-21T20:58:22Z'
labels: []
dependencies:
  - TASK-14
  - TASK-16
  - TASK-24
documentation:
  - doc-1
modified_files:
  - design/curriculum/competencies.toml
  - design/curriculum/competencies.html
  - design/helpers/README.md
  - design/helpers/render_competencies.py
  - design/helpers/review.template.html
  - design/helpers/test_competencies.py
ordinal: 15000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The TOML and HTML catalogue describe earlier lab problems. Instructors need to see which current competencies those activities practise and which have individual evidence.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 competencies.toml maps relevant problems and checks to valid CMP IDs while preserving problem keys and identifying gaps.
- [x] #2 Regenerated competencies.html links to the authoritative targets and distinguishes practice from individual evidence for each CMP.
- [x] #3 Renderer tests reject unknown IDs and both drift checks and the competency tests pass.
- [x] #4 The review distinguishes historical evidence from planned Lecture Polls checks and identifies competencies supported only by automatic results.
- [x] #5 The catalogue and tests place live debugger observation in the formative lab pilot, distinguish guided participation from independent evidence and remove the separate defense requirement.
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
1. Cross-check all plan keys, detailed checks and the exam proposal against the CMP records.
2. Add validated mappings and an offline per-CMP evidence view with explicit gaps, historical context and a separate formative debugger visit.
3. Test invalid references and classification boundaries, regenerate all reviews and verify drift, links and design tests.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Kept stable problem keys and mapped checks separately because a result can cover only part of a problem. Agreed checks alone determine the automatic-only warning for CMP-005. CMP-018 and CMP-020 have no mapped practice. The proposed labs 5–6 visit records TA help separately and leaves the optional Week 7 observation intact.

All three renderer drift checks and all 43 design tests passed, including invalid CMP references and evidence classifications. Verified 29 document links and exercised weekly filters, result drill-down and CMP navigation in headless Chromium. No required checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Published a linked review of all 20 CMP records, with evidence gaps, historical context, planned Lecture Polls checks and the exam pilot. Guided debugger participation carries no points or separate defense requirement. The catalogue describes opportunities, not observed attainment. Weekly progression is tracked in TASK-107.
<!-- SECTION:FINAL_SUMMARY:END -->
