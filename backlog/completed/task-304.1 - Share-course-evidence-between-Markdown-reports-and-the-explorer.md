---
id: TASK-304.1
title: Share course evidence between Markdown reports and the explorer
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T12:49:03Z'
updated_date: '2026-12-30T13:08:13Z'
labels:
  - design
  - curriculum
  - instructor-views
dependencies: []
references:
  - design/helpers/plans.py
  - design/helpers/course_coverage.py
  - design/helpers/render/render_competencies.py
  - design/helpers/render/progression.py
  - design/helpers/render/render_scope.py
  - design/helpers/tests
  - TASK-165
documentation:
  - doc-25
  - doc-9
  - doc-18
  - doc-23
  - doc-24
modified_files:
  - design/helpers/README.md
  - design/helpers/compare_evidence.py
  - design/helpers/competency_model.py
  - design/helpers/course_evidence.py
  - design/helpers/fixtures/evidence-56e267b.json
  - design/helpers/render/progression.py
  - design/helpers/render/render_competencies.py
  - design/helpers/render/render_scope.py
  - design/helpers/render/weekly_intent.py
  - design/helpers/tests/test_competencies.py
  - design/helpers/tests/test_knowledge.py
parent_task_id: TASK-304
type: enhancement
ordinal: 182000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Separate renderers currently assemble overlapping schedules, teaching links and competency data. Reuse the existing Python analyses and in-memory SQLite model so a change in one authoritative source reaches every consumer with the same meaning. Preserve the different rules for preparation, broad teaching coverage and exact performance.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 A shared build-time model exposes all eleven plans, canonical catalogue identities, topic membership, expectations, timed events, operations, checks, source locations and relationships from the pinned inputs. It requires no persistent database or second authored mapping.
- [x] #2 Queries retain actor, order, decision scope, role, knowledge action or exact level, guidance, review state, assumptions and provenance. They preserve the difference between planned and authored evidence, a reviewed absence and missing information.
- [x] #3 A fixture change to one scheduled source reaches both report and export consumers. Regression cases cover shared items, multiple targets on one check, untimed activities and unresolved records without duplicating checks or minutes.
- [x] #4 Record a reproducible comparison with the current report inputs for later migration checks. The comparison captures counts, evidence identities and relevant findings without committing private records.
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
1. Extract the existing SQLite review builder and share scheduled, preparation and teaching analyses with Markdown and export queries.
2. Test source changes, identities, timing, review scope and unresolved evidence against the existing consumers.
3. Record a reproducible aggregate and digest comparison on pinned inputs, check renderer drift and run tests.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Extracted the existing in-memory competency model and broad teaching rows. The build keeps separate analyses for exact scheduled performance, weekly teaching and preparation with intrinsic prerequisites. Stored only aggregate counts and SHA-256 fingerprints from 56e267b. All nine comparison groups matched after extraction. Focused schedule and export tests passed.

Kept activities and prompts separate from occurrences so shared targets cannot multiply minutes or checks. The pinned build verifies all eleven plans, catalogue IDs, operation ownership and source files. The fixture covers a guidance edit, multi-target checks, shared membership, reviewed gaps, unknown timing and unresolved authored evidence. The helper suite passed 519 tests and 695 subtests before the new tests were collected. A final run of the four affected test files passed 65 tests including the three additions and 406 subtests. Scope, competencies, coverage and revision passed --check. No generated changes. Unrelated wiki and lab publication checks were outside this change.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Shared course inputs and analyses now feed Markdown and in-memory explorer queries. The documented comparison matches all nine groups at 56e267b, including 403 scheduled events, 422 preparation events and 363 findings. The internal model contains private fields. TASK-304.11 owns selection and validation for public export.
<!-- SECTION:FINAL_SUMMARY:END -->
