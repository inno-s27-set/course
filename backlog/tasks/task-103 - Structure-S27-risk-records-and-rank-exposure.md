---
id: TASK-103
title: Structure S27 risk records and rank exposure
status: Done
assignee:
  - '@codex'
created_date: '2026-12-21T13:19:46Z'
updated_date: '2026-12-21T13:19:59Z'
labels: []
dependencies: []
references:
  - design/risks/README.md
modified_files:
  - design/risks/README.md
  - design/risks/risk/RISK-001.md
  - design/risks/risk/RISK-002.md
  - design/risks/risk/RISK-003.md
  - design/risks/risk/RISK-004.md
  - design/risks/risk/RISK-005.md
  - design/risks/risk/RISK-006.md
  - design/risks/risk/RISK-007.md
  - design/risks/risk/RISK-008.md
  - design/risks/risk/RISK-009.md
  - design/risks/risk/RISK-010.md
  - design/risks/risk/RISK-011.md
  - design/risks/risk/RISK-012.md
  - design/risks/risk/RISK-013.md
  - design/risks/risk/RISK-014.md
  - design/risks/risk/RISK-015.md
  - design/risks/risk/RISK-016.md
  - design/risks/risk/RISK-017.md
  - design/risks/risk/RISK-018.md
  - design/risks/risk/RISK-019.md
  - design/risks/risk/RISK-020.md
ordinal: 64000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Reviewers need to compare risks across the course and find the evidence and response for each rating quickly.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 All 20 records use headings and preserve ratings in frontmatter, rationale and links.
- [x] #2 The register defines the exposure scale and shows correct scores in priority order.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [x] #1 All acceptance criteria are verified and subtasks completed.
- [x] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [x] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [x] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Keep the derived score only in the index to avoid another copy in each record. Higher impact breaks ties. ESLint and Prettier passed. Standalone markdownlint flagged line lengths under its default rules. No generated inputs changed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Structured all 20 records and ranked exposure for review. Verified ratings and links against the prior records and checked scores and ordering. Reviewers must update the index when ratings change.
<!-- SECTION:FINAL_SUMMARY:END -->
