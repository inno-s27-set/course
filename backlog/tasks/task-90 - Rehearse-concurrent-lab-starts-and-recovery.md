---
id: TASK-90
title: Rehearse concurrent lab starts and recovery
status: To Do
assignee: []
created_date: '2026-12-21T12:29:23Z'
updated_date: '2026-12-26T08:23:25Z'
labels: []
dependencies: []
references:
  - design/risks/risk/concurrent_downloads.md
  - design/risks/risk/laptop_differences.md
  - design/risks/risk/staging_build_failure.md
ordinal: 51000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Repeated setup and failed deployments can consume investigation time.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Record simultaneous cold and repeat starts, dependency requests, cache misses, resets and failed retries on the intended laptop and VM matrix.
- [ ] #2 Show minutes left and non-starters per lab against 100 minutes, including a timed fallback for each failure mode.
- [ ] #3 Record the responsible role, evidence, remaining gaps and next review in each referenced risk.
- [ ] #4 Start 25 cold clients together and force a cache miss. Apply the 100-minute comparison only to labs 2–9. Interrupt a staging deployment, retry twice and compare revision, data and checker results with a clean start.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
