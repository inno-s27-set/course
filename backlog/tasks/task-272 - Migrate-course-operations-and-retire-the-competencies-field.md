---
id: TASK-272
title: Migrate course operations and retire the competencies field
status: Done
assignee:
  - '@codex'
created_date: '2026-12-28T11:28:28Z'
updated_date: '2026-12-28T17:09:21Z'
labels: []
dependencies:
  - TASK-271
  - TASK-274
references:
  - design/model.md
  - labs/lab-07/lab/exercises/exercise-01/exercise.ncl
documentation:
  - doc-19
ordinal: 167000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Migrate lectures, labs and checks to the three contracts in DOC-19 after the authoring rules and validators are ready. Preserve prerequisite-only actions and distinguish instructor exposure from student performance. Keep unrelated competency catalogues and references intact.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 All authored sources, fixtures and examples use Demonstration for instructor modelling, LearningOperation for student activity and AssessmentOperation for checks. Include Lab 7 start-and-launch as a worked example.
- [x] #2 Every operation declares requires. Supporting learning actions such as locate-handler explicitly declare practises = [] and retain their position, demands and tools. Validators reject omitted relationships and empty demonstration or assessment targets.
- [x] #3 Review Lecture 3 trace-writes, knowledge-only and tool-only actions, and all quiz solutions. Preserve broad evidence where appropriate and add reviewed missing competency levels only for genuine performance objectives.
- [x] #4 Compare prerequisites, introductions, practice, assessment, knowledge actions, tools and guidance by operation and exact level before and after migration. Document and review evidence changes and regrouping.
- [x] #5 Legacy competencies on operations fails validation. Course validation, report generation, drift checks and relevant tests pass with current author guidance.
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
1. Compare the post-274 baseline with the migrated lectures, labs and quiz solutions by scoped operation and exact level.
2. Enforce the three operation contracts, update fixtures and author guidance, and regenerate course reports.
3. Verify the live export, tests, course validation, wiki, lab guides and all report drift checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Baseline from load_plans across 11 weeks contains 171 distinct steps. Exact level targets exist on 15 lecture steps, 44 lab steps and 19 lab solutions. The remaining 13 lecture steps, 27 lab steps, 8 lab solutions and 45 quiz solutions include entire activities and checks with no level evidence. Regrouping alone cannot cover these. Lecture 7 join-accounts introduces a whole competency. Lab 7 locate-handler requires locate-code at its original position. Keep these separate from exact levels. Lab 7 supplies a reset and a manual page/log check, with no required automated smoke test.

Returned to To Do pending TASK-273 and TASK-274. Explicitly empty practice is intentional for supporting student actions. No fourth operation type is planned.

Handoff on 2026-12-28. TASK-273 and TASK-274 are done. TASK-272 is In Progress. Course changes are local, largely staged, with no parent commit. Three local submodule commits are pinned in the course index: labs 002fc8b, lectures 97bb5c2, assessment eefc732. None was pushed. Keep labs clean at the indexed pin for load_plans. The original course HEAD is 4d13817. Review both staged and unstaged changes. backlog/TODO.md was already modified by the user.

Evidence audit: compared load_plans output by ordered scoped operation ID, actor, relationship, exact reference, knowledge actions, tools, guidance, support and changed-case across 11 weeks. Temporary files /tmp/272base, /tmp/272new, /tmp/272inv.py and /tmp/compare272.py hold the snapshots and comparison if still available. Baseline 171 becomes 170 (16 staff, 82 student including 25 with empty practice, 72 solutions). The sole regrouping is Lecture 7 identify-filters into filter-choices, carrying composite-key apply as a prerequisite before the same Basic select-record introduction. The old staff assumption was not itself a demonstration. join-accounts stays broad. Other action order, tool classifications, knowledge annotations and guidance were preserved. Lecture 3 trace-writes introduces both storage concepts with an observation. The student prediction remains separate. Lab 7 locate-handler still requires locate-code in place with targeted VS Code.

Operation-reference counts before to after: prerequisites unchanged at 11 concepts, 2 principles and 2 whole competencies. Introductions unchanged at 16 concepts, 1 principle and 16 levels, whole competencies 1 to 2 (Lecture 3 mark-stalled-service models recovery). Practice unchanged at 29 concepts and 15 principles, levels 61 to 58, whole competencies 0 to 3. Assessments unchanged at 16 concepts and 6 principles, levels 25 to 24, whole competencies 45 to 50 counting the original quiz metadata once. The only removed exact claims were Lab 7 Exercise 1 Basic start-and-check on start-and-launch and reload-and-match, plus Basic match-events on reload-and-match and match-request. Existing runs and conditional resets are allowed, no smoke-check explanation or request-to-write explanation is required. Keep broad run-known-revision and trace-behavior and the manual procedure. Four previously unannotated judged results now have broad targets: Lab 3 retry, Lab 4 identify-host and verify-route, Lab 7 show-polls. No new indicator warranted. All 45 printed quiz selections explicitly assess the previous whole competency, retaining sampling and no level claim. Planned events 546 to 551. Generated progression loses only the four reviewed level occurrences. Tool report changes include moved source lines.

Verification: course validation passed all 11 weeks. All 15 renderers ran and passed --check, wiki and all lab README checks passed (/tmp/log272, /tmp/reports272). This preceded the final removal of dead flat-tool branches in plans.py, course_coverage.py and render_tools.py. Focused rerun 94 tests and 66 subtests passed (/tmp/recheck272), lecture tests 9 and 33 subtests passed (/tmp/lec272), two repaired topic cases passed (/tmp/topicsfix272). /tmp/top272 shows two remaining issues: Invalid CMP reference instead of Unknown or conflicting, and 175 min no longer matches (generated Week 3 shows 190 min). Check the custom subset before updating. /tmp/pytest272 is an older run excluding three operation test files, /tmp/other272 a newer run excluding plans. Both were still running at handoff. /tmp/op272 had one staff fixture failure fixed in /tmp/recheck272. Do not infer a clean full suite yet. The sandbox failed at loopback setup, so commands used escalation. Automatic review rejected broad direct rewrites. Candidate submodule changes were evaluated in /tmp/course272 and compared before application. Use small contextual patches.

Final verification supersedes the handoff above. The live export matched all 170 audited operations, including the 45 original quiz competencies. The custom topic subset showed 190 minutes in Week 3 and three recovery links. Updated the duration and CMP diagnostic assertions, simplified fixture mutations and made the remaining supporting and assessment test relationships explicit. The full suite passed 446 tests and 523 subtests. A separate run on the final fixture edits passed 119 tests and 2 subtests. All 11 plans validated, all 15 renderers regenerated and passed drift checks, and wiki and lab README checks passed. No required checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Migrated staff demonstrations, student actions and check solutions to explicit relationships. Removed legacy operation fields and preserved weekly intent. Documented the Lab 7 example, retained 25 supporting actions with empty practice and replaced four unsupported Basic occurrences with broad evidence. Reviewed the Lecture 7 regrouping and all quiz selections. All 446 tests, 523 subtests, course validation and generated documentation checks passed. The three private repository commits remain local and need publishing before others can fetch the pins.
<!-- SECTION:FINAL_SUMMARY:END -->
