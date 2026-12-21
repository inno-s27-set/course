---
id: TASK-75
title: Give each SET constraint and assumption its own design record
status: Done
assignee:
  - '@codex'
created_date: '2026-12-21T06:45:11Z'
updated_date: '2026-12-21T06:47:04Z'
labels: []
dependencies: []
ordinal: 36000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Stable record paths let reviewers trace individual design premises and their evidence across course decisions.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 All CON and ASM IDs retain their meaning and appear in indexed records with status.
- [x] #2 Internal links resolve and existing external citations remain usable.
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
Split both catalogues into stable records and migrate course and Lecture Polls references directly. Verify names, headings and record contents.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
With permission to edit Lecture Polls, updated both QR-001 citations directly and removed the old pages to avoid duplicate indexes. Old bookmarks will need updating. Verified 137 design links and both external targets locally, compared all original bodies and ran three drift checks, 35 helper tests and git diff --check in both repositories. No remote publication attempted.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Indexed 16 constraints and three assumptions with preserved IDs and explicit statuses. Course and Lecture Polls references resolve locally. Publish the new course paths before relying on the updated GitHub links.
<!-- SECTION:FINAL_SUMMARY:END -->
