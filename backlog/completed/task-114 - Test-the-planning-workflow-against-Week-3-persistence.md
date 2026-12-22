---
id: TASK-114
title: Test the planning workflow against Week 3 persistence
status: Done
assignee:
  - '@codex'
created_date: '2026-12-21T15:36:19Z'
updated_date: '2026-12-22T08:22:30Z'
labels:
  - curriculum
dependencies:
  - TASK-113
  - TASK-111
references:
  - design/plans/plan/PLAN-003/plan.toml
documentation:
  - doc-3
modified_files:
  - design/curriculum/competencies.html
  - design/curriculum/tools.md
  - design/curriculum/topic-coverage.md
  - design/helpers/test_briefs.py
  - design/helpers/test_competencies.py
  - design/helpers/test_plans.py
  - design/helpers/test_tools.py
  - design/plans/plan/PLAN-003/README.md
  - design/plans/plan/PLAN-003/plan.toml
  - design/software-variants/briefs/SV-003.md
  - design/software-variants/sv/SV-003.md
ordinal: 75000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A second pilot must show that supplied lookups, environment interventions and missing records work without forcing SQL or tally-specific fields into every plan. See the matching section in doc-3 for implementation and validation.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Week 3 includes the standalone recovery and both EX-001 activities with their timings, support, tools and evidence.
- [x] #2 SV-003 and its brief distinguish restart, replacement, corrected mount, fresh volume and unavailable storage on the relevant environments.
- [x] #3 Both pilots render together. Tests show no SQL practice from a hidden lookup and no duplicated exercise requirements.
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
1. Detail the Week 3 lecture predictions, 15/35/50-minute activities, supplied probes, tool use and sampled demonstrations. 2. Map local and staging storage scenarios and control observations in SV-003. 3. Regenerate and compare both pilots, test deduplication and hidden SQL, and run the design checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Added 90 minutes of lecture modeling and predictions. Retained standalone application recovery and the 35/50-minute EX-001 pair, including supplied probes, Git and staging assumptions and sampled evidence. Local recovery, restart, replacement and unavailable access precede corrected-mount tests on laptop and independent staging. An empty volume and reattachment control distinguish hidden data from loss. CAP-001 still lacks an executable lookup. Both pilots render together. Inspected the generated guides, briefs, tool report, topic and competency changes. All 61 tests and four drift checks passed. Regression covers one EX-001 requirement set and no hidden SQL practice. Design diff check passed, global diff check flags pre-existing syllabus.md:208. No runtime rehearsal performed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Detailed the persistence pilot and separated laptop recovery from staging verification. Independent review confirmed timing, scope and tool evidence across both pilots. All 61 tests and four drift checks passed. The executable lookup remains missing and no runtime rehearsal was performed.
<!-- SECTION:FINAL_SUMMARY:END -->
