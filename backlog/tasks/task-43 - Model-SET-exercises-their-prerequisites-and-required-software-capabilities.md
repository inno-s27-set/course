---
id: TASK-43
title: Model SET exercises, their prerequisites and required software capabilities
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T22:43:49Z'
updated_date: '2026-12-20T22:48:03Z'
labels: []
dependencies: []
references:
  - design/model.md
  - design/glossary.md
  - design/constraints.md
  - design/weeks/WEEK-03/plan.toml
modified_files:
  - design/model.md
  - design/glossary.md
type: docs
ordinal: 43000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Weekly activities describe teaching coverage and time, but it is hard to tell which parts of an investigation depend on prior learning or on the application and lab environment. When evaluating Lecture Polls or a replacement, course authors need to identify which exercises remain feasible and which outcomes are at risk.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The model and glossary distinguish an exercise from a scheduled activity, allow one exercise to span activities and allow activities without an exercise.
- [x] #2 Exercise links identify outcomes and required operations, distinguishing assumed knowledge and skills from concepts, principles and operations students develop through practice.
- [x] #3 The model distinguishes tools used to perform operations from software under investigation and connects capabilities required by exercises to those provided by the application or lab environment.
- [x] #4 The model links applicable course constraints to exercises and software and explains how available capabilities limit exercise feasibility and how exercises inform software requirements.
- [x] #5 The diagram and relationship tables agree on cardinalities, sources of truth and which links are proposed versus recorded today.
- [x] #6 A Week 3 example connects compare and repair to one persistence exercise and shows how a missing capability affects the exercise and its learning outcome.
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
1. Distinguish exercises, activities, tools, software and capabilities in the glossary.
2. Align the model diagram and tables on link ownership, cardinality and current versus proposed links.
3. Trace the Week 3 persistence exercise and a hypothetical capability gap to W3-02. Verify links, plan details and design checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
The exercise view separates proposed links from existing activity outcomes. Deriving outcomes through activities avoids a second outcome list and leaves unscheduled exercises without a plan-specific outcome. Reviewed all nine diagram relationships against the table. Verified investigation 2, timing, W3-02, OP-010 and OP-015 against Week 3. All 82 local links and anchors, three renderer drift checks, 26 design tests and git diff --check for design passed. Mermaid CLI unavailable, so diagram rendering was not tested.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Updated the model and glossary to trace exercise prerequisites, practice and software requirements to scheduled outcomes. The Week 3 example shows why restart alone cannot establish W3-02. Design tests and drift checks passed. TASK-44 will pilot the records and verify actual software support.
<!-- SECTION:FINAL_SUMMARY:END -->
