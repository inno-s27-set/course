---
id: TASK-174
title: Migrate topic guides for quality, security and testing
status: Done
assignee:
  - '@codex'
created_date: '2026-12-24T16:33:55Z'
updated_date: '2026-12-24T18:40:54Z'
labels:
  - wiki
dependencies:
  - TASK-169
  - TASK-171
references:
  - design/topics/quality.md
documentation:
  - doc-7
modified_files:
  - design/plans/quality.md
  - design/plans/security.md
  - design/plans/testing.md
  - wiki/examples/wrong_file.md
  - wiki/examples/wrong_file.ncl
  - wiki/quality.md
  - wiki/quality.ncl
  - design/competencies/cmp/CMP-018.md
  - design/competencies/cmp/CMP-018.ncl
  - design/competencies/cmp/CMP-020.md
  - design/competencies/cmp/CMP-020.ncl
  - design/curriculum/overview.md
  - design/curriculum/scope.md
  - design/curriculum/topic-coverage.md
  - design/curriculum/topic-outcomes.md
  - design/curriculum/weeks.md
  - design/plans/observability.md
  - design/plans/plan/PLAN-008/README.md
  - design/plans/plan/PLAN-008/plan.ncl
  - design/plans/review.md
  - design/problems/prob/PROB-003.md
  - design/registry.ncl
  - design/topics/README.md
  - design/topics/concept-examples.md
  - design/topics/observability.md
  - wiki/README.md
  - wiki/access.md
  - wiki/access.ncl
  - wiki/examples/README.md
  - wiki/registry.ncl
  - wiki/test_build.py
  - wiki/testing.md
  - wiki/testing.ncl
  - wiki/wiki.ncl
ordinal: 102000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Students need the reusable explanations and reasoning currently mixed with instructor material in design/topics/. Include related entries from concept-examples.md and reuse shared investigations.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Each named guide has a documented destination for its engineering content, inline illustrations and worked investigations. Students can reach them through the wiki.
- [x] #2 Course scope, teaching notes, proposals and checks remain available in design or linked Backlog records with their status intact. Incoming links resolve.
- [x] #3 The standalone export has no private dependencies, instructor answers or unreleased exercise solutions. Wiki checks and affected course reviews pass.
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
1. Preserve quality, security and testing cases, checks and proposals in design/plans and redirect incoming links. Retain source guides for TASK-175.
2. Extend access and testing, add a quality article and connect one fictional investigation across all three. Include the three relevant concept illustrations without reproducing exercise answers.
3. Regenerate wiki and course reviews, verify links, export and coverage and run tests with the pinned labs clone. Record evidence for independent review.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Preserved cases, proposal status and assessment material in design/plans/{quality,security,testing}.md. Each plan links to its student reading (quality, access or testing) and the shared fictional photo archive investigation. The three concept examples use the existing authorization, test oracle and measurement boundary anchors. Existing basket and download illustrations cover the latter two safely. Original guides remain for TASK-175. The quality topic explicitly shares measurement boundary as in the guide. Its additional Week 3, 4 and 7 report rows are all Unknown and establish no teaching evidence. Week 8 review input revision changed with its plan link.

Wiki build, drift check, 17 wiki tests and standalone export passed. Verified all 860 local links in changed pages, reciprocal investigation links, no missing or escaping paths in the export and preserved instructor text after link normalization. Tested generated reviews, lab README checks and all 120 design tests without skips in an isolated local clone with labs pinned to 712b808. Rechecked wiki drift, registry, scope and readiness after the reviewer clarified the fictional workload. Logs in /tmp/task174.ekRg4y/{pinned,review,wiki-tests}.log. The scenario is illustrative, with no live load test or GitHub preview.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Published quality, access and testing guidance with a shared fictional download investigation. Clarified which requests share a filename and the prediction for reversing the request order. Preserved proposal status and teaching checks in design plans without adding teaching evidence. Independent review reached all 25 standalone pages, verified 860 local links and confirmed 17 wiki tests, 120 pinned design tests and generated reviews passed. No live load test or GitHub preview. Original guides await TASK-175.
<!-- SECTION:FINAL_SUMMARY:END -->
