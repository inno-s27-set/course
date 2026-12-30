---
id: TASK-304.16
title: Verify the new views against the existing course evidence
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T12:51:07Z'
updated_date: '2026-12-30T18:50:07Z'
labels:
  - design
  - curriculum
  - instructor-views
dependencies:
  - TASK-304.15
references:
  - design/AGENTS.md
  - design/helpers/tests
  - design/curriculum/reviews/inventory.md
  - design/helpers/tests/test_revision_release.py
  - design/assessment/assessment.md
  - lectures/lecture-07/README.md
  - assessment/practical-checks.md
documentation:
  - doc-25
  - doc-9
  - doc-23
  - doc-24
modified_files:
  - design/curriculum/reviews/README.md
  - design/curriculum/reviews/instructor-views.md
  - design/helpers/explorer/review.test.mjs
  - design/helpers/tests/test_public_views.py
parent_task_id: TASK-304
type: task
ordinal: 197000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Shortening a report can accidentally erase rare teaching links, change the meaning of a missing cell or expose private material through the embedded dataset. Compare the old and new views while both remain available, using identical pinned course inputs. Give the retirement task a reviewable record of what moved.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Record a before-and-after comparison for all eleven weeks with the course and pinned input revisions. Reconcile exact events and levels, topic membership, professional mappings, prerequisites, assumptions, guidance, tool use, minutes, unique checks, review states and unresolved findings. Explain each discrepancy and point to a replacement for each old lookup.
- [x] #2 Walk through Week 3 storage, Week 4 loopback, Week 7 vote changes and tools, a partial week and the Week 10–11 assessment chain. Confirm Markdown and the offline UI agree within the scope of each rule, including unknowns and reviewed gaps.
- [x] #3 Run scheduled-input validation, relevant Python and frontend tests, type checks, repeatable regeneration and drift checks. Verify file:// operation with the network disabled, keyboard navigation and source links. Check all generated public content, including the embedded payload, against private sentinel fixtures.
- [x] #4 Record broken links or missing anchors in maintained Markdown, HTML, templates, Nickel strings, tests and pinned consumers. Each old heading and unique piece of guidance has a destination or documented disposition before removal. Keep private comparisons out of public outputs.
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
1. Pin the course and imported revisions and compare both generations of reports with the public snapshot, week by week.
2. Exercise real offline lookups, source links, private sentinel inputs and repeated builds. Run the scheduled input validator, drift checks and suites.
3. Inventory headings, guidance and incoming links across maintained and pinned sources. Record discrepancies and migration destinations in a dated review.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Compared both generations at 8808dc9 with the pinned labs, lectures and assessment checkouts. The dated review gives each heading family a destination, reconciles all 248 positive role triples and explains differences in evidence scope. Private comparisons ran locally. The committed tests mark quiz fields in memory, compare public output with the embedded snapshot and walk the pilot, partial plan and defense offline.

All 595 Python tests, four offline Chromium tests, Svelte type checks, eleven-plan validation, eleven renderer drift checks and the export check passed. Hash seeds 52 and 87 reproduced the exact JSON and HTML. Legacy coverage, prerequisite and catalogue renderers also passed a one-off sentinel check. The baseline link scan resolved 1,696 distinct targets and all 653 entity sources. No required checks skipped. Existing trailing whitespace in unrelated backlog/TODO.md remains untouched.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Recorded the eleven-week before-and-after comparison, added publication and offline regression tests, and verified the pinned build. No missing links at the comparison revision. TASK-304.17 must preserve linked minutes and authored guidance, update the Week 5 source and keep working routes for the pinned Week 7 lecture and both practical check fragments. Legacy pages remain in place for that migration.
<!-- SECTION:FINAL_SUMMARY:END -->
