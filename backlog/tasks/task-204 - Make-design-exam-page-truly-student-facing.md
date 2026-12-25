---
id: TASK-204
title: Make design exam page truly student-facing
status: Done
assignee: []
created_date: '2026-12-25T20:29:12Z'
updated_date: '2026-12-25T20:35:34Z'
labels: []
dependencies: []
references:
  - design/assessment/exam.md
  - assessment/exam.md
modified_files:
  - design/assessment/exam.md
  - assessment/exam.md
ordinal: 150000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
TASK-203 moved most staff guidance from design/assessment to the instructor-only assessment submodule, but design/assessment/exam.md still opens with design/TA framing and mixes staff-oriented sentences into otherwise student-addressed Lab 10/11 instructions. Audit every sentence, move any instructor-only information not already in assessment/exam.md there (deduplicating against existing content), and rewrite the design page so a student can read it top to bottom without staff asides.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 design/assessment/exam.md contains no staff/TA/designer-addressed instructions, verdicts, or internal pilot framing
- [x] #2 Any instructor information removed from design/assessment/exam.md is present in assessment/ (added only where missing, without duplication)
- [x] #3 All existing headings and anchors in design/assessment/exam.md are preserved and incoming links still resolve
- [x] #4 Student-facing facts (165 minutes, frozen submission, defense sequence, report prompts, independence rules) remain accurate and complete
- [x] #5 Renderers, drift checks, and relevant design tests pass; generated outputs regenerated if affected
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
1. Audit design/assessment/exam.md sentence by sentence against assessment/exam.md, grading.md, operations.md, and sibling design files; classify student-facing vs instructor-only and check for duplicates.
2. Move missing instructor-only material into assessment/, deduplicated, preserving wording where it is staff guidance.
3. Rewrite design/assessment/exam.md in second person for exam candidates only, keeping every heading/anchor and all student facts (timing, independence, report prompts, defense sequence, frozen submission).
4. Search incoming links and line-number references in reviews/renderers; update or regenerate affected outputs and run drift checks plus relevant tests.
5. Verify in the assessment submodule (it is a separate git repo) and record validation in TASK-204.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Audit outcome: remaining staff material in design/assessment/exam.md was the opening design/TA framing (lines 3-7), third-person staff subjects (staff supply/retrieve, TA changes, assess the student), pilot wording, and CDR/CON navigation. Rewrote those sentences in second person for candidates, keeping the same 94-line structure, every heading/anchor, and all student facts; line-number citations in curriculum reviews therefore stay valid and no generated output changed. Tradeoff: headings "Proposed report..." and "Defense capacity" retained verbatim because many published/admin links anchor to them (TASK-203 precedent). Added a Design references section at the end of assessment/exam.md (appending preserves assessment line citations): CDR-005/006/007/008 decisions, target competencies, course constraints incl. CON-016, the staff-supplied package (starting state, reset instructions, measurable criteria, incomplete check), the short-Markdown rationale, and the staff grading-calibration pointer. Deduped: submission retrieval/receipt preservation, live-defense marking and hints, capacity rehearsal, and pilot timing/calibration were already in assessment/exam.md, assessment/grading.md, and assessment/operations.md, so they were not copied again. Verified: grep finds no TA/staff/pilot/CDR/CON markers in the design page; link+anchor check passes for both files; nix fmt 0 changed; all 11 renderer --check suites and wiki --check pass; test_course_coverage, format_views, competency_records, registry, labs (10), readiness, briefs, competencies, tools, problems, plans, prerequisites, exercises, workload all pass.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Rewrote design/assessment/exam.md so it reads top to bottom as instructions to exam candidates: second-person Lab 10 steps, report prompts and defense sequence, with no TA/staff/designer address, pilot framing, or CDR/CON navigation; all headings, anchors, the 94-line structure, and student facts (165 minutes, frozen submission, independence, early/scheduled defense) are preserved, so incoming links and review line citations still resolve and no generated output changed. Added the missing instructor material to the end of assessment/exam.md as Design references (CDR-005/006/007/008, competencies, constraints incl. CON-016, staff-supplied package, Markdown-report rationale, grading-calibration pointer; submodule commit 40af5f1, pushed before pinning). Deduped against existing assessment content: retrieval/receipts, live-defense marking, hints, capacity rehearsal and pilot calibration were already in assessment/exam.md, grading.md and operations.md. Verified with link/anchor checks, nix fmt (0 changed), all renderer --check suites plus wiki, and the design test suites (course coverage, format views, competency records, registry, labs, readiness, briefs, competencies, tools, problems, plans, prerequisites, exercises, workload). Follow-up noted, not done: sibling design/assessment/grading.md still mixes TA-addressed marking instructions into its student summary and could get the same treatment separately.
<!-- SECTION:FINAL_SUMMARY:END -->
