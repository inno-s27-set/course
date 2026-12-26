---
id: TASK-219
title: Publish entry, minimum and target proficiency for SET indicators
status: Done
assignee:
  - '@codex'
created_date: '2026-12-26T10:47:50Z'
updated_date: '2026-12-26T12:01:35Z'
labels:
  - curriculum
dependencies:
  - TASK-218
references:
  - design/curriculum
  - design/competencies/competency.ncl
documentation:
  - doc-10
modified_files:
  - design/AGENTS.md
  - design/README.md
  - design/competencies/cmp/diagnose_discrepancy.md
  - design/competencies/cmp/diagnose_discrepancy.ncl
  - design/competencies/competency.ncl
  - design/curriculum/expectations.md
  - design/helpers/README.md
  - design/helpers/render/render_competency_records.py
  - design/helpers/tests/test_competency_records.py
  - design/helpers/tests/test_registry.py
  - design/plans/review.md
ordinal: 140000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
SET instructors need to see the entry, minimum and target alongside the performance and evidence for each indicator. Keeping these judgments in the competency record gives the course overview and individual pages one source.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Each diagnosis indicator owns an expectations record with entry, minimum and target in design/competencies/cmp/diagnose_discrepancy.ncl. Pending judgments, no entry requirement and no passing minimum are distinguishable.
- [x] #2 Generated design/curriculum/expectations.md and CMP pages agree on entry, minimum and target and preserve the existing Software Project mapping.
- [x] #3 Tests accept equal thresholds and higher targets, reject minimum above target, duplicate indicator keys and invalid levels, and detect stale views.
- [x] #4 Authoring guidance explains ownership and shows how to record proposed values without changing grading rules.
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
1. Add required indicator expectations and validation to the Nickel contract and populate diagnosis. 2. Generate the SET overview including unmigrated competencies and show proposals alongside indicator levels on CMP pages. 3. Document ownership, purposes and proposal status. 4. Test validation, rendering and freshness and verify the Software Project mapping.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Clarified with the course author: assume no prior diagnosis proficiency in Python. Interpreting a supplied observation is sufficient for the proposed Basic minimum. Use Intermediate targets throughout the pilot. Publish proposals now and review coverage in TASK-221. Explain entry assumptions, passing minima and teaching targets separately. Compare only minimum with target for ordering. Include unmigrated competencies explicitly in the overview. Mechanism and counterevidence minima remain under discussion.

Confirmed Intermediate for independently explaining both cases and Basic for identifying counterevidence. Required explicit judgments prevent a missing value from implying no requirement. Entry guides teaching, so only minimum and target are ordered. Both views use the same labels and records. The other 19 competencies remain visible without invented thresholds. Regeneration refreshed the week 3 and 7 review input revisions. All 211 tests and 179 subtests passed, as did all renderer drift checks, wiki, 11 plans, lab README checks and git diff --check. No checks skipped. Software Project mapping, HTML review and assessment files unchanged.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Published proposed entry, minimum and target levels for four diagnosis indicators and documented authoring and validation. Both generated views agree and pass drift checks. TASK-221 will review practice and individual evidence before policy changes.
<!-- SECTION:FINAL_SUMMARY:END -->

## Questions & answers

<!-- SECTION:QUESTIONS:BEGIN -->
### Q1

Asked 2026-12-26T11:43:14Z by @codex

> Which entry assumptions, proposed minima and teaching targets should the four diagnosis indicators publish? In particular, should independent selection of an observation be required, and should challenging an explanation have a passing minimum?

Answered 2026-12-26T11:57:22Z by @codex

> All four indicators assume no prior proficiency and target Intermediate. Propose Basic minima for comparing causes, interpreting a supplied observation and identifying counterevidence. Require Intermediate for explaining the mechanism: independently connect evidence to explain both the failure and a similar successful case. These are proposals pending coverage review.
<!-- SECTION:QUESTIONS:END -->
