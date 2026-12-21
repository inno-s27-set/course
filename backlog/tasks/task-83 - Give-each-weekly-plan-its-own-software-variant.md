---
id: TASK-83
title: Give each weekly plan its own software variant
status: Done
assignee:
  - '@codex'
created_date: '2026-12-21T10:03:39Z'
updated_date: '2026-12-21T10:06:31Z'
labels: []
dependencies: []
modified_files:
  - design/software/full-pilot.md
  - design/software/sv/SV-004.md
  - design/software/sv/SV-005.md
  - design/software/sv/SV-006.md
  - design/software/sv/SV-007.md
  - design/software/sv/SV-008.md
  - design/software/sv/SV-009.md
  - design/software/sv/SV-010.md
  - design/software/sv/SV-011.md
  - design/README.md
  - design/course-decisions/cdr/CDR-002.md
  - design/curriculum/scope.md
  - design/delivery/lab-lifecycle.md
  - design/exercises/README.md
  - design/glossary.md
  - design/helpers/README.md
  - design/helpers/plans.py
  - design/helpers/relationships.md
  - design/helpers/render_scope.py
  - design/helpers/test_plans.py
  - design/model.md
  - design/plans/PLAN-001/README.md
  - design/plans/PLAN-002/README.md
  - design/plans/PLAN-003/README.md
  - design/plans/PLAN-003/plan.toml
  - design/plans/PLAN-004/README.md
  - design/plans/PLAN-004/plan.toml
  - design/plans/PLAN-005/README.md
  - design/plans/PLAN-006/README.md
  - design/plans/PLAN-007/README.md
  - design/plans/PLAN-008/README.md
  - design/plans/PLAN-009/README.md
  - design/plans/PLAN-010/README.md
  - design/plans/PLAN-011/README.md
  - design/plans/README.md
  - design/software/README.md
  - design/software/sv/SV-001.md
  - design/software/sv/SV-002.md
  - design/software/sv/SV-003.md
  - design/software/sw/SW-001.md
ordinal: 44000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Weekly lecture and lab changes need independently revisable software scopes without repeating choices on activities.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Every plan owns one matching weekly variant and activities cannot override it
- [x] #2 Guides and generated reviews trace scope to lectures and scheduled lab exercises and preserve pilot evidence
- [x] #3 Design checks and regression tests pass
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
Derive each variant ID from the plan week, move the full pilot to a reference page, migrate scopes and guides, then regenerate reviews and test ownership and prerequisites.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Derived IDs avoid duplicate configuration. Retained the unscheduled pilot as a reference and documented old IDs. Only Weeks 3 and 4 have explicit exercise links. Nine new scopes are unverified drafts.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Mapped all 11 plans to matching variants and regenerated reviews with distinct scheduled exercises. All 38 tests, three drift checks, 704 local links and design whitespace checks passed. No design checks skipped. Runnable builds remain outside this design change.
<!-- SECTION:FINAL_SUMMARY:END -->
