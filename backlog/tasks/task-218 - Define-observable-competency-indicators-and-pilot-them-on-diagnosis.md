---
id: TASK-218
title: Define observable competency indicators and pilot them on diagnosis
status: Done
assignee:
  - '@codex'
created_date: '2026-12-26T10:47:37Z'
updated_date: '2026-12-26T10:53:52Z'
labels:
  - curriculum
dependencies: []
references:
  - design/competencies/competency.ncl
documentation:
  - doc-10
modified_files:
  - design/competencies/competency.ncl
  - design/competencies/cmp/diagnose_discrepancy.ncl
  - design/competencies/cmp/diagnose_discrepancy.md
  - design/helpers/README.md
  - design/helpers/render/render_competency_records.py
  - design/helpers/tests/test_competency_records.py
  - design/plans/review.md
ordinal: 139000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Current CMP records describe a single expected performance. Instructors need to distinguish a student who can interpret a supplied observation from one who can select it independently.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The shared model and authoring guidance define stable indicator keys within each CMP and observable Basic, Intermediate and Advanced descriptors for the same action.
- [x] #2 The generated diagnosis page shows the progression, evidence and support for each indicator, preserving existing evidence limits and pilot status.
- [x] #3 Tests cover invalid or incomplete descriptors and duplicate identities. Existing CMP references and unmigrated records remain usable during rollout.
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
1. Add optional, locally keyed indicators with three required descriptors, evidence and support to the CMP contract and authoring guide.
2. Render the four diagnosis actions separately while retaining the existing evidence and exam proposal.
3. Test malformed and duplicate indicators, legacy output and pilot content. Regenerate and check design outputs and run pytest.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Kept the existing CMP ID and evidence overview. An optional nonempty array preserves authored order and allows incremental migration. Keys are unique within the CMP so another competency can reuse an action key. The four diagnosis actions separate supplied reasoning from independent choices without changing exam coverage or the proposed minimum. The contract verifies structure and nonblank text. Instructors review whether the three descriptions assess the same action. Regeneration refreshed the week 3 and 7 readiness input hashes.

Verified the generated diagnosis sections and unchanged exam proposal, legacy page rendering, local key reuse, duplicate rejection and missing or blank fields. All design regeneration and drift checks, wiki, plans, lab README checks and git diff --check passed. Full pytest passed with 208 tests and 156 subtests. No checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added optional keyed indicators and authoring guidance. The generated diagnosis pilot describes four actions at Basic, Intermediate and Advanced levels with evidence and support. Existing CMP references and exam rules remain intact. All checks passed. TASK-219 owns SET thresholds and TASK-220 owns the remaining progressions.
<!-- SECTION:FINAL_SUMMARY:END -->
