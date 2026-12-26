---
id: TASK-213
title: Generate slug-based risk records from Nickel
status: Done
assignee:
  - '@codex'
created_date: '2026-12-26T08:22:27Z'
updated_date: '2026-12-26T08:33:57Z'
labels: []
dependencies: []
ordinal: 162000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Use the competency catalogue workflow to keep risk pages and their register consistent.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 All twenty risks retain their content and have slug-based sources, pages and links.
- [x] #2 Generation and freshness checks cover the register and records.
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
Reuse the shared catalogue renderer with a risk contract, migrate records and incoming references, then compare content and verify freshness and ranking.

Review the migration against the original records, validate manually maintained register links, preserve YAML strings for owner and iteration, and test generation and drift detection.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Reused catalog_records for identity, page and table checks. Preserved frontmatter and manual coverage mapping. Updated open task references via Backlog CLI and kept completed task history intact. Compared all 20 pages with originals after normalizing IDs and notices. Checked 213 links, catalogue and design renderer freshness, wiki build, git diff --check and full pytest suite (186 tests and 139 subtests passed).

Review found that manual coverage links bypassed validation and unquoted owner or iteration values could break YAML or change type. Validated guide links before writing, quoted both fields, documented the Nickel contract and added regression tests. Matched all 20 original pages after normalization and verified 213 design links including heading anchors. All four catalogue freshness checks, competency HTML check, git diff --check and pytest passed (189 tests and 139 subtests).
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
All 20 risks now use RISK:<key> and generate from Nickel with calculated exposure and ranked index. Documentation, course decisions and active task references are current. Historical task paths retain their original IDs.

The coverage map remains manually authored. Generation and freshness checks now reject unknown risk targets and mismatched ID labels in it. Owner and iteration remain strings in YAML.
<!-- SECTION:FINAL_SUMMARY:END -->
