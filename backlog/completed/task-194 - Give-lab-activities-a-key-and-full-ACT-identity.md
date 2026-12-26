---
id: TASK-194
title: Give lab activities a key and full ACT identity
status: Done
assignee: []
created_date: '2026-12-25T17:30:15Z'
updated_date: '2026-12-25T17:30:29Z'
labels:
  - curriculum
dependencies: []
references:
  - design/contracts.ncl
  - design/helpers/plans.py
modified_files:
  - design/contracts.ncl
  - design/helpers/README.md
  - design/helpers/labs.py
  - design/helpers/plans.py
  - design/helpers/render_prerequisites.py
  - design/labs/README.md
  - design/plans/review.md
  - design/plans/teaching.ncl
  - labs
type: enhancement
ordinal: 140000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Lab exercise activities carried only a local slug in id, unlike operations which already carry a local slug in key plus their full OP@ identity in id. Generated reports already qualified activity references downstream, so authored records, contracts and helpers disagreed on the stored form. Scope is lab exercises only: lecture activities keep the slug in id, and local requires and check checkpoint references remain activity keys.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Every authored lab activity has a unique local key slug and id ACT@LAB-NN//EX-NN//<key> (17 activities in lab-03, lab-04 and lab-07)
- [x] #2 Activity contract accepts a slug or full ACT@ id with optional key, and validation rejects a key that differs from the id tail or a fully qualified id outside the owning exercise
- [x] #3 Helpers and teaching.ncl resolve activities by key when present, with requires and checkpoint still naming local keys
- [x] #4 labs.py validates lab-01 through lab-10 and the fixture, plans.py validates 11 weekly plans, all renderer checks and helper test suites pass, and render_lab_readmes --check passes
- [x] #5 Authoring docs in design/helpers/README.md and design/labs/README.md document key plus full ACT identity for lab activities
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
Scope decisions: lab exercises only, lecture activities keep slug-only ids; operation precedent mirrored (optional key, slug-or-full id) so synthetic and fixture records remain valid; local requires and checkpoint references keep naming the activity key; teaching.activities indexes by key when present.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Migrated 17 authored lab activities to key + ACT@LAB-NN//EX-NN//<key> (labs submodule b7ea15a, pinned in the parent commit carrying this task). Updated contracts.ncl, plans.py activity_slug/validate_activity, labs.py prefix check, render_prerequisites.py and teaching.ncl key indexing; regenerated review.md readiness hashes for weeks 3, 4 and 7. Validation: all labs lab-01..10 and the fixture pass labs.py and render_lab_readmes --check; plans.py validates 11 plans; all renderer --check pass; helper suites pass (labs 10, exercises 14, plans 38, course_coverage 12, format_views 1, competency_records 5, registry 10, readiness 7, briefs 5, competencies 15, tools 10, problems 4, prerequisites 8, workload 3); Nickel format and Prettier pass.
<!-- SECTION:FINAL_SUMMARY:END -->
