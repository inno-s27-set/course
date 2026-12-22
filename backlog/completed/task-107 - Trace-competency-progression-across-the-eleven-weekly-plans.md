---
id: TASK-107
title: Trace competency progression across the eleven weekly plans
status: Done
assignee:
  - '@codex'
created_date: '2026-12-21T15:35:50Z'
updated_date: '2026-12-22T07:14:30Z'
labels:
  - curriculum
dependencies:
  - TASK-15
references:
  - design/curriculum/competencies.toml
documentation:
  - doc-3
modified_files:
  - design/AGENTS.md
  - design/curriculum/competencies.toml
  - design/curriculum/competencies.html
  - design/helpers/README.md
  - design/helpers/render_competencies.py
  - design/helpers/review.template.html
  - design/helpers/test_competencies.py
ordinal: 68000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A competency target alone leaves unclear when students choose a method or explain a changed case. Build on the CMP mapping in TASK-15. See the matching section in doc-3 for implementation and validation.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Every active CMP has a chronological review with source links or explicit gaps, including an initial review before rollout.
- [x] #2 The review separates modelling, guided and independent practice, assumptions and sampled checks, preserving unknown support.
- [x] #3 Tests distinguish a supplied lookup, a student-selected filter and an automatic result.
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
1. Join CMP records and existing plan, outcome, activity and check mappings in teaching order.
2. Add a source-linked initial review to each catalogue card, recording decision ownership and support only where prompts justify it.
3. Test gaps, shared samples, supplied and adapted lookups and automatic results. Regenerate and check design outputs.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Reviewed all 20 current and proposed CMP records against 11 plans. Kept decision judgments in competencies.toml because activity-level tool guidance cannot establish who selected a method. Derived outcomes and eligible check weeks from source links so the shared debugger visit retains one identity. CMP-012 has no later required transfer prompt. Actual hints remain delivery evidence.

Nix validation passed all three renderers and drift checks, 23 plan, 14 competency, 6 tool and 3 workload tests. Inspected rendered CMP-012 and CMP-003 and verified local file links. git diff --check -- design backlog passed. Full git diff --check flags unrelated pre-existing trailing whitespace at syllabus.md line 208. No design checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added a source-linked initial progression review for each CMP with explicit gaps and support distinctions. Tests cover supplied and adapted lookups, shared observations, unknown guidance and automatic results. All 46 tests and generated views passed. Revisit support judgments as weekly prompts are detailed. The review makes no claims about delivered hints or attainment.
<!-- SECTION:FINAL_SUMMARY:END -->
