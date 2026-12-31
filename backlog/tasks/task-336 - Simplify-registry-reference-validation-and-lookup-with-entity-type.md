---
id: TASK-336
title: Simplify registry reference validation and lookup with entity-type
status: To Do
assignee: []
created_date: '2026-12-31T15:54:30Z'
labels:
  - nickel
dependencies:
  - TASK-334
references:
  - design/catalog-contracts.ncl
documentation:
  - doc-31
  - doc-30
ordinal: 171000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Reference guesses competency and level from absent kind or present performance. Canonical defaults missing kind to competency. Explicit types allow both paths to classify records consistently while retaining independent identity checks.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Reference and Canonical use entity-type for dispatch on typed records. Missing kind, performance presence and ID prefixes no longer serve as substitutes for a type. ID parsing remains where needed for validation and lookup.
- [ ] #2 Negative tests reject missing or incompatible types on references, mismatched domain kinds, forged keys, unknown IDs and duplicate aliases where uniqueness is required. Canonical membership checks remain effective.
- [ ] #3 Reference export tests and registry checks pass. Plan and lab coverage, teaching maps and compact ID edges remain equivalent to the baseline.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
