---
id: TASK-212
title: Generate course decision records from Nickel
status: Done
assignee:
  - '@codex'
created_date: '2026-12-26T08:08:14Z'
updated_date: '2026-12-26T08:19:10Z'
labels: []
dependencies: []
ordinal: 161000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Give course decisions the same explicit identities and generation workflow as competencies.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Each decision has a slug key, full CDR ID and directly applied Nickel contract.
- [x] #2 Generate and drift-check pages and index, preserving decision text and updating links.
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
1. Reuse the catalog loader and sections contract for CDR sources. 2. Generate pages and index and migrate links. 3. Test validation, drift and content preservation.

4. Review direct Nickel validation, index-only drift and migrated links. Fix gaps and verify against the original decision bodies and full suite.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Reused the catalogue loader, shared Markdown table formatter and ordered sections contract to preserve varied decision headings. Compared all 11 generated bodies with the originals and checked 180 links and anchors. Drift checks passed for decisions, competencies, constraints, scope and the HTML review. The existing suite passed (174 tests, 139 subtests), and the three new decision tests passed separately.

Review reproduced a mismatched ID passing direct Nickel export. The contract now checks equality with CDR:<key>. Shared generation rejects duplicate index markers before writing to avoid losing authored text. Added regression coverage for both, filename agreement and status-only index drift. Verified all 11 bodies and 182 local links, 181 tests and 139 subtests, wiki, plans, lab READMEs and all renderer checks. The readiness check required refreshing two unrelated input revisions for weeks 3 and 4, kept separate.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Generated 11 slug-keyed course decisions and their index from directly validated Nickel sources. Updated links, enforced ID/key agreement during standalone export and guarded against ambiguous index replacement. All checks passed after refresh. Two assessment link edits remain local to the separate submodule.
<!-- SECTION:FINAL_SUMMARY:END -->
