---
id: TASK-135
title: Retire the shared capability catalog and weekly software variant records
status: Done
assignee:
  - '@codex'
created_date: '2026-12-22T16:29:50Z'
updated_date: '2026-12-22T20:16:23Z'
labels:
  - curriculum
dependencies:
  - TASK-134
references:
  - design/helpers/README.md
  - design/checks.md
  - design/delivery/full-pilot.md
  - design/exercises/README.md
documentation:
  - doc-5
modified_files:
  - design/AGENTS.md
  - design/README.md
  - design/capabilities/README.md
  - design/capabilities/cap/CAP-001.md
  - design/capabilities/cap/CAP-002.md
  - design/capabilities/cap/CAP-003.md
  - design/capabilities/cap/CAP-004.md
  - design/capabilities/cap/CAP-005.md
  - design/capabilities/cap/CAP-006.md
  - design/capabilities/cap/CAP-007.md
  - design/capabilities/cap/CAP-008.md
  - design/capabilities/cap/CAP-009.md
  - design/capabilities/cap/CAP-010.md
  - design/capabilities/cap/CAP-011.md
  - design/capabilities/cap/CAP-012.md
  - design/capabilities/cap/CAP-013.md
  - design/capabilities/cap/CAP-014.md
  - design/capabilities/cap/CAP-015.md
  - design/capabilities/cap/CAP-016.md
  - design/capabilities/cap/CAP-017.md
  - design/capabilities/cap/CAP-018.md
  - design/capabilities/cap/CAP-019.md
  - design/capabilities/cap/CAP-020.md
  - design/checks.md
  - design/course-decisions/cdr/CDR-002.md
  - design/curriculum/weeks.md
  - design/delivery/lab-lifecycle.md
  - design/exercises/README.md
  - design/exercises/ex/EX-003.md
  - design/exercises/ex/EX-003.ncl
  - design/exercises/ex/EX-004.md
  - design/exercises/ex/EX-004.ncl
  - design/exercises/ex/EX-005.md
  - design/exercises/ex/EX-005.ncl
  - design/exercises/ex/EX-007.md
  - design/exercises/ex/EX-007.ncl
  - design/exercises/ex/EX-008.md
  - design/exercises/ex/EX-008.ncl
  - design/exercises/ex/EX-009.md
  - design/exercises/ex/EX-009.ncl
  - design/exercises/ex/EX-010.md
  - design/exercises/ex/EX-010.ncl
  - design/exercises/ex/EX-011.md
  - design/exercises/ex/EX-011.ncl
  - design/glossary.md
  - design/helpers/README.md
  - design/helpers/plans.py
  - design/helpers/relationships.md
  - design/helpers/render_briefs.py
  - design/helpers/render_competencies.py
  - design/helpers/render_readiness.py
  - design/helpers/render_scope.py
  - design/helpers/test_briefs.py
  - design/helpers/test_competencies.py
  - design/helpers/test_exercises.py
  - design/helpers/test_plans.py
  - design/helpers/test_readiness.py
  - design/model.md
  - design/software-variants/README.md
  - design/software-variants/full-pilot.md
  - design/software-variants/sv/SV-001.md
  - design/software-variants/sv/SV-002.md
  - design/software-variants/sv/SV-003.md
  - design/software-variants/sv/SV-004.md
  - design/software-variants/sv/SV-005.md
  - design/software-variants/sv/SV-006.md
  - design/software-variants/sv/SV-007.md
  - design/software-variants/sv/SV-008.md
  - design/software-variants/sv/SV-009.md
  - design/software-variants/sv/SV-010.md
  - design/software-variants/sv/SV-011.md
  - design/topics/backend.md
  - design/topics/testing.md
  - design/delivery/full-pilot.md
ordinal: 96000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Once all plans use exercise interfaces, maintaining parallel CAP and SV records and legacy readers would leave competing sources for authors and reviewers.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Remove obsolete CAP and SV records, indexes and legacy parsing after checking that useful standalone material, pilot findings and evidence remain accessible.
- [x] #2 Active authoring guidance, links, templates, generated reports and validation use exercise-local requirements and the relevant lecture or assessment sources. Historical records remain intact.
- [x] #3 Regression tests, regeneration and link checks pass without the catalogs. No current plan requires a weekly software version or a globally registered capability.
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
1. Check migrated fixtures, evidence and pilot findings and move the independent pilot assessment to delivery.
2. Remove the catalogs and legacy readers, update guidance and adapt regression fixtures.
3. Regenerate all reviews, run tests and verify links and references.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Removed the 20 shared capability records, 11 weekly records and both indexes. Preserved the specification assessment and pinned VM evidence in design/delivery/full-pilot.md. Checked the Week 3 and 4 controls against EX-001 and EX-002, and the Week 7 fixtures, grading cases and deferred repair sequence against PLAN-007, assessment.md and exercises/week-7.md. Rehearsal still requires a matching pin, environment, activity results and exercise-qualified verdicts. Historical Backlog records and lab pins are unchanged.

All six design renderers regenerated and passed --check. All 76 tests passed under nix develop. Local Markdown and HTML link and heading checks passed across design, labs/README.md and Lab 07. git diff --check passed for design. External URLs and live application behavior were not tested. Nine separate pinned lab placeholder READMEs still name former SV IDs. No course plan depends on them.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Retired the CAP and SV catalogs and their readers. Plans, briefs and rehearsal checks now use scheduled EX requirements and direct lecture, standalone and assessment needs. Preserved pilot findings and VM evidence under delivery. All six drift checks, 76 tests and local links passed. Separate lab placeholder text remains at its existing pins.
<!-- SECTION:FINAL_SUMMARY:END -->
