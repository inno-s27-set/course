---
id: TASK-48
title: Review Observability independently for request correlation
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T23:18:51Z'
updated_date: '2026-12-20T23:23:46Z'
labels:
  - topics
  - goldfish
dependencies:
  - TASK-47
references:
  - design/topics/observability.md
  - design/model.md
ordinal: 48000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Goldfish review of TASK-47. Use a different agent in a fresh session without the author’s conversation. Reconstruct the case from design/topics/observability.md, the model and linked sources before comparing with the author’s conclusions. Match a changed vote to a server event (OP-004). What else proves persistence? Check Week 4 log evidence.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The review records the revision or files examined and independently answers the case and its changed condition, citing evidence and limits.
- [x] #2 Trace members through the exercise, capability evidence and generated coverage. Check shared activities, minutes, guidance and assessment claims against the plans and grading rules.
- [x] #3 Record independent design/AGENTS.md check results and a verdict. Cite locations for findings and verify corrections or link outstanding follow-up tasks.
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
1. Reconstruct the vote and ambiguous request cases from the model and sources.
2. Audit catalogue links, coverage, support, time and grading.
3. Compare with TASK-47 and run design checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Reviewed 8807e6c against design/model.md and Lecture Polls f9eedfd README and QR-001. In design/topics/observability.md#worked-example the latest choices predict A=1 and B=1. Match the response ID r8 to its unique handler entry in the same deployment. Entry can precede rollback. With competing writes excluded, use a separate session to read committed poll 17 choices before and after. Ana changes A to B and Ben stays A. This establishes state at read time. Replacement survival needs EX-001. Without IDs the coincident requests remain ambiguous. Isolate a new attempt or collect a shared identifier.

The sole member OP-004 is practised in proposed EX-003, which assumes OP-001. CAP-011 tests distinct IDs beyond CAP-009 event retrieval. CAP-001 supplies keyed lookup. SW-001 lacks all three and SW-002 leaves viewer retrieval unverified. The pilot specification precludes a live rehearsal.

design/weeks/WEEK-04/plan.toml and design/curriculum/topic-coverage.md lines 51–56 agree. EX-002 shares guided probe (35 min) and retest (30 min) with Networking, counted once alongside verify-build (35 min) for 100 investigation minutes. W4-02 route-demo samples direct laptop reachability with a prepared view, matching an isolated read by time, path and status. Check filters and ingestion against a successful control before interpreting silence. Week 3 remains unknown. No credit for independent source selection or vote persistence follows. Under assessment/assessment.md#formative-practical-checks and assessment/grading.md lines 64–66, record help and retain the two required participations without extra points or a new pass condition.

Verdict agrees with TASK-47. No corrections needed. Ran all three design/AGENTS.md renderers with no design diff, all three drift checks and 29 tests (8 competencies, 6 tools, 15 weeks). All passed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Accepted 8807e6c. The guided Week 4 route check supports reachability only. Concurrent vote correlation and committed reads remain unscheduled pending runnable software and rehearsal. All design checks passed.
<!-- SECTION:FINAL_SUMMARY:END -->
