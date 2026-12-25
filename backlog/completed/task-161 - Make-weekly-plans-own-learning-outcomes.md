---
id: TASK-161
title: Make weekly plans own learning outcomes
status: Done
assignee:
  - '@codex'
created_date: '2026-12-23T11:51:54Z'
updated_date: '2026-12-23T12:19:17Z'
labels: []
dependencies: []
ordinal: 89000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Lectures and labs need to share outcomes independently of exercise ownership.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Plan-local OUT-NN definitions resolve for lectures, labs and checks with qualified external references
- [x] #2 Validation, tests, generated reviews and authoring guidance reflect the new ownership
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
Migrate definitions and references, update assembly and validation, then regenerate and test.

Review outcome resolution, use the shared registry for named references, and verify public and full assembly.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Moved all 13 definitions to outcomes.ncl for plans 003, 004 and 007. Session and lab activities reference local IDs. Standalone labs check the format, and course assembly resolves membership. Kept instructor evidence in the lab to preserve independent export. The local labs commit bebab19 is staged as the course pin. Compared Nickel exports with the prior labs revision and confirmed all 13 definitions and the rest of each exercise are unchanged apart from IDs and ownership.

All 118 helper tests passed across the run and targeted rerun. Corrected a negative test whose old foreign ID became valid locally. Checked all 11 weekly plans, 10 renderer drift checks, student READMEs for 10 labs and the fixture, Week 7 deck export, and 60 qualified HTML links. No remote push.

Review found that different weeks reuse local outcome numbers. Generate named, plan-qualified bindings from literal keys and IDs without requiring an existing registry. Check ownership before converting to local IDs, including in standalone labs. Updated authoring instructions, fixture, lab pin and readiness revisions. All 120 helper tests passed across module runs and plan test batches after fixing validation order and the lecture export assertion. All 11 plans and 10 renderer drift checks passed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Weekly plans own all 13 outcomes. Lectures, labs, checks and prerequisites use the generated registry. Qualified bindings prevent silent wrong-week matches. The staged course pin now points to local labs commit fb31a13. Publish the labs commit before sharing the course pin.
<!-- SECTION:FINAL_SUMMARY:END -->
