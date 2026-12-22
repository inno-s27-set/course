---
id: TASK-113
title: Generate weekly software implementation briefs
status: Done
assignee:
  - '@codex'
created_date: '2026-12-21T15:36:18Z'
updated_date: '2026-12-22T08:19:10Z'
labels:
  - curriculum
dependencies:
  - TASK-112
references:
  - design/software-variants/README.md
documentation:
  - doc-3
modified_files:
  - design/AGENTS.md
  - design/helpers/plans.py
  - design/helpers/render_briefs.py
  - design/helpers/test_briefs.py
  - design/software-variants/README.md
  - design/software-variants/sv/SV-007.md
  - design/software-variants/briefs/SV-001.md
  - design/software-variants/briefs/SV-002.md
  - design/software-variants/briefs/SV-003.md
  - design/software-variants/briefs/SV-004.md
  - design/software-variants/briefs/SV-005.md
  - design/software-variants/briefs/SV-006.md
  - design/software-variants/briefs/SV-007.md
  - design/software-variants/briefs/SV-008.md
  - design/software-variants/briefs/SV-009.md
  - design/software-variants/briefs/SV-010.md
  - design/software-variants/briefs/SV-011.md
ordinal: 74000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Product authors need a reproducible handoff that explains what each version must enable and which teaching requirement justifies it. See the matching section in doc-3 for implementation and validation.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 A deterministic generator produces an instructor brief per week with source links, explicit gaps and a drift check.
- [x] #2 Only scheduled lab exercises contribute exercise capabilities. Demonstrations, standalone tasks and checks contribute their own explicit needs.
- [x] #3 Week 7 covers every state and acceptance scenario. Tests reject orphan references and prevent feature inheritance or unsupported readiness claims.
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
1. Resolve explicit capability links from distinct lab exercises and map direct needs and gaps from each plan and variant. 2. Render and link separate instructor briefs with a deterministic drift check. 3. Test provenance, missing references, evidence boundaries and regeneration, then run shared design checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Generated eleven instructor briefs from weekly plans and matching variants. Scheduled lab exercises contribute distinct capabilities through their Required capabilities links. Checks and standalone work cite local acceptance scenarios separately. Reject orphan references, surface gaps and keep capability support unverified independently of build status. Four renderers and drift checks passed. All 60 tests passed including six brief tests. Design whitespace check passed, repository check still flags existing syllabus.md:208. No release or private build tested.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Generated all 11 instructor briefs with linked exercise requirements, direct needs, gaps and a drift check. Independent review verified provenance and orphan rejection. All 60 tests and four drift checks passed. Briefs leave untested capability support unverified.
<!-- SECTION:FINAL_SUMMARY:END -->
