---
id: TASK-50
title: Review Integration independently for staging revision checks
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T23:18:54Z'
updated_date: '2026-12-20T23:26:55Z'
labels:
  - topics
  - goldfish
dependencies:
  - TASK-49
references:
  - design/topics/integration.md
  - design/model.md
modified_files:
  - design/topics/integration.md
  - design/software/sw/SW-002.md
  - design/exercises/ex/EX-004.md
ordinal: 50000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Goldfish review of TASK-49. Use a different agent in a fresh session without the author’s conversation. Reconstruct the case from design/topics/integration.md, the model and linked sources before comparing with the author’s conclusions. Compare a passing workflow (OP-014) with the deployed revision (OP-009). Check Week 4 and EX-002.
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
Reconstruct the workflow and runtime verdicts at 66c413b, trace both exercises and Week 4 coverage, correct inconsistent release evidence, then regenerate and run all design checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Independent review of 66c413b using design/model.md and topics/integration.md before reading TASK-49. OP-014 needs the named test result for b2. A formatting-only success says nothing about vote replacement. OP-009 expects b2 on VM loopback. Runtime a1 with checkout b2 is stale. Redeploy, confirm b2, then check the same voter and poll separately. Missing metadata leaves identity unresolved and blocks dependent checks under assessment/assessment.md § Matching a deployment to a submission. Matching IDs leave runtime settings and data open.

Verified weeks/WEEK-04/plan.toml and README against curriculum/topic-coverage.md and competencies.toml. W4-01 guides OP-009 in verify-build (35 min), sampled by guided build-demo. EX-002 uses probe (35) and shared retest (30) for W4-02. Retest assumes deployment and route-demo samples routing. Count 100 min once plus 80 routine. These eligible samples add no points or individual minimum. Guided participation counts toward the required period check. OP-014 remains unknown in mapped weeks and EX-004 unscheduled, consistent with TASK-49.

Corrected topics/integration.md § Worked example to require test evidence beyond green status. SW-002 CAP-008 called for the same build across a configuration change, conflicting with the submission rule. Hold code and data fixed, change the build ID and probe before and after deployment per CAP-012. EX-004 now links both providers and CON-012. SW-001 lacks runtime identity and vote fixture, SW-002 leaves CAP-012/013 unverified. All three renderers ran without output changes, all three drift checks passed, competencies 8/8, tools 6/6, weeks 15/15 passed. Verified local links, anchors and design whitespace. No live rehearsal because the pilot is specification-only.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Pass after corrections. Clarified test selection, release identity across the binding patch and both provider gaps. All design checks passed. Live VM and workflow evidence remain unverified pending a runnable pilot.
<!-- SECTION:FINAL_SUMMARY:END -->
