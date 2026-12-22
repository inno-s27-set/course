---
id: TASK-143
title: Define lab-owned Nickel specs and local exercise IDs
status: Done
assignee:
  - '@codex'
created_date: '2026-12-22T21:50:10Z'
updated_date: '2026-12-22T22:34:00Z'
labels:
  - curriculum
  - nickel
dependencies:
  - TASK-142
references:
  - design/exercises/exercise.ncl
  - labs/README.md
documentation:
  - doc-6
modified_files:
  - design/AGENTS.md
  - design/README.md
  - design/exercises/exercise.ncl
  - design/exercises/shared.ncl
  - design/labs/lab.ncl
  - design/labs/exercise.ncl
  - design/helpers/labs.py
  - design/helpers/plans.py
  - design/helpers/test_labs.py
  - labs/README.md
  - design/helpers/fixtures/lab-07/lab/lab.ncl
  - design/helpers/fixtures/lab-07/lab/exercises/exercise-01/exercise.ncl
  - design/helpers/fixtures/lab-07/lab/exercises/exercise-03/exercise.ncl
ordinal: 100000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The global exercise catalog and weekly plan currently split ownership of a lab schedule and the exercises it runs. Independent lab authors need a contract they can validate alongside their software.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 A lab fixture imports shared course contracts and declares its environment, time budget, investigations, standalone activities and ordered exercise allocations in lab/lab.ncl.
- [x] #2 Each exercise.ncl supports student instructions, required curriculum items, local outcomes, teaching roles, activity estimates, support, capabilities and instructor evidence.
- [x] #3 Tests accept EX-03 in two labs, resolve LAB-07/EX-03/predict across repositories and reject duplicate local IDs, missing references and invalid budgets. Reordering preserves identity.
- [x] #4 The lab stack and activity operation_tools reference the same TOOL registry. A fixture lists FastAPI and PostgreSQL in the stack, identifies psql for querying and keeps exercise knowledge requirements separate.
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
1. Reuse existing Nickel outcome and activity shapes in lab and exercise contracts. Keep legacy records readable.
2. Validate local references, registry membership and nested schedule budgets in a course checkout. Index by qualified IDs.
3. Exercise a public fixture in two lab paths, document authoring and run regression checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Extracted common Nickel shapes so legacy proposals and new lab records share validation. The lab owns ordered allocations and routine time. Activity minutes remain estimates, allowing the fixture to reserve 55 minutes for 45 minutes of work. Only scheduled exercises enter the qualified index. The public fixture exercises relative imports without private credentials. The student record separates publishable instructions from instructor evidence.

Verified all nine renderer drift checks and 94 helper tests in nix develop. Re-ran test_labs.py after adding checkout ID validation. Task files passed whitespace checks. Repository-wide git diff --check flags an unrelated existing space in syllabus.md line 208. No relevant checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added lab and exercise contracts, a public fixture, qualified reference resolution and authoring instructions. Tests verify EX-03 across two checkouts, stable IDs after reordering, separate stack and operation tools, and rejection of bad references and budgets. All 94 tests and nine drift checks passed. README generation, weekly composition and private lab migration remain in TASK-144, TASK-145 and TASK-147.
<!-- SECTION:FINAL_SUMMARY:END -->
