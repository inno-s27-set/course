---
id: TASK-324.3
title: Publish a Week 1 setup and recovery checklist
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T21:51:01Z'
updated_date: '2026-12-30T22:06:36Z'
labels:
  - students
  - student-views
dependencies:
  - TASK-324.1
references:
  - design/plans/plan/PLAN-01/setup.md
  - design/delivery/lab-lifecycle.md
  - wiki/devshell.md
  - wiki/ssh.md
documentation:
  - doc-29
modified_files:
  - students/setup.md
  - students/README.md
  - students/faq.md
  - design/plans/plan/PLAN-01/setup.md
parent_task_id: TASK-324
type: docs
ordinal: 185000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Students may be blocked before the lab opens. The preparation checklist is mixed with an instructor demonstration and minute-by-minute staffing guidance. The checks need to remain discoverable if the Lab 0 name changes.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 students/setup.md separates preparation before class from in-class work and shows how to check the supported environment, access and local readiness using available instructions.
- [x] #2 Students can identify the first failing step, find the matching reference and bring a safe description that excludes credentials and private logs. Unavailable scripts and proposed checks are not presented as working requirements.
- [x] #3 Setup is accessible from the handbook and relevant FAQ entries. The Week 1 plan points to it while staff timing, demonstration and VM provisioning remain in design.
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
1. Extract manual preparation and in-class checks from Week 1, retaining staff proposals in design.
2. Link the checklist from the handbook, FAQ and teaching plan.
3. Verify safe recovery routes, links and formatting.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
The handbook, both setup questions and the Week 1 plan point to manual checks. Traced missing commands, a client without a Docker server, and missing libraries to distinct steps and a sanitized TA report. Kept proposed automation, timing and demonstrations in design. Verified 48 links and fragments, Git and Nix version checks, remote lookup, ESLint, Prettier and scoped whitespace. No generated files affected. Live services, platform installations and the released lab were outside this documentation check.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Published the Week 1 checklist for preparation, local verification and safe recovery. Links and formatting passed. Exact dependency and smoke-test commands remain with each released lab.
<!-- SECTION:FINAL_SUMMARY:END -->
