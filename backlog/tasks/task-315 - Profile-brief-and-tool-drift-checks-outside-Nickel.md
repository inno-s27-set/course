---
id: TASK-315
title: Profile brief and tool drift checks outside Nickel
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T16:26:01Z'
updated_date: '2026-12-30T17:25:57Z'
labels:
  - performance
  - testing
dependencies: []
references:
  - design/helpers/tests/test_briefs.py
  - design/helpers/tests/test_tools.py
  - design/helpers/render/render_briefs.py
  - design/helpers/render/render_tools.py
  - design/helpers/format_views.py
documentation:
  - doc-27
modified_files:
  - backlog/docs/doc-27 - Remaining-pytest-bottlenecks-after-fixture-reuse.md
type: spike
ordinal: 209000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Brief determinism and drift took 18.58 s including 8.34 s in Nickel. Tool drift took 9.77 s with no observed in-process Nickel calls. Repeated generation includes several stages whose costs are still unknown.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Measure loading, rendering, formatting and subprocess costs for each drift test, separating nested timings to avoid double counting.
- [x] #2 Identify the largest repeatable cost and recommend a measured change or explain why further changes would compromise determinism, stale-file detection or check-mode file preservation.
- [x] #3 Record commands, repeated timings and test outcomes in doc-27.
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
1. Profile both drift test methods in fresh pytest processes using nested wall timers for load, render, format, Nickel and subprocess calls.
2. Repeat measurements and evaluate a targeted change against determinism, stale detection and file preservation.
3. Document the reproduction commands, timing breakdown and test outcomes in doc-27.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Three fresh paired runs passed. The median formatter subprocess cost was 4.78 s for briefs and 5.09 s for tools. A separate test-local experiment keeps both brief writes independent and reuses exact formatting inputs during checks.

The probe excluded nested time from each parent and kept the Nix lookup separate from formatter runs. Reusing identical formatting inputs during checks reduced launches from seven to three. A shared production cache could hide formatter changes, so the experiment stayed local to each test. The full suite was not repeated for this documentation-only spike.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Recorded the executable probe, stage timings and recommendations in doc-27. Both tests passed in three baseline and three experimental processes. Median call time fell from 11.694 to 9.365 s for briefs and from 6.076 to 2.670 s for tools. The probe assumes fixed formatter settings. No generator or test changes were made.
<!-- SECTION:FINAL_SUMMARY:END -->
