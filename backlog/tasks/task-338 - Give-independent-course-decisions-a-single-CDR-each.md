---
id: TASK-338
title: Give independent course decisions a single CDR each
status: Done
assignee:
  - '@codex'
created_date: '2027-01-01T13:40:38Z'
updated_date: '2027-01-01T13:54:47Z'
labels: []
dependencies: []
references:
  - design/course-decisions/README.md
modified_files:
  - design/README.md
  - design/assumptions/asm/prior-tool-experience.md
  - design/assumptions/asm/prior-tool-experience.ncl
  - design/constraints/con/consistent-delivery.md
  - design/constraints/con/consistent-delivery.ncl
  - design/constraints/con/exam-timetable.md
  - design/constraints/con/exam-timetable.ncl
  - design/constraints/con/personal-laptops.md
  - design/constraints/con/personal-laptops.ncl
  - design/constraints/con/practice-forks.md
  - design/constraints/con/practice-forks.ncl
  - design/constraints/con/tool-learning-time.md
  - design/constraints/con/tool-learning-time.ncl
  - design/course-decisions/README.md
  - design/course-decisions/cdr/allocate-lab-time.md
  - design/course-decisions/cdr/allocate-lab-time.ncl
  - design/course-decisions/cdr/allow-checker-retries.md
  - design/course-decisions/cdr/allow-checker-retries.ncl
  - design/course-decisions/cdr/assess-concepts-on-paper.md
  - design/course-decisions/cdr/assess-concepts-on-paper.ncl
  - design/course-decisions/cdr/combine-assessments.md
  - design/course-decisions/cdr/combine-assessments.ncl
  - design/course-decisions/cdr/deploy-from-source.md
  - design/course-decisions/cdr/deploy-from-source.ncl
  - design/course-decisions/cdr/design-investigations.md
  - design/course-decisions/cdr/design-investigations.ncl
  - design/course-decisions/cdr/discard-staging-state.md
  - design/course-decisions/cdr/discard-staging-state.ncl
  - design/course-decisions/cdr/evaluate-lecture-polls.md
  - design/course-decisions/cdr/evaluate-lecture-polls.ncl
  - design/course-decisions/cdr/evaluate-supplied-repairs.md
  - design/course-decisions/cdr/evaluate-supplied-repairs.ncl
  - design/course-decisions/cdr/fit-practice-in-class.md
  - design/course-decisions/cdr/fit-practice-in-class.ncl
  - design/course-decisions/cdr/grade-lab-results.md
  - design/course-decisions/cdr/grade-lab-results.ncl
  - design/course-decisions/cdr/isolate-exercises.md
  - design/course-decisions/cdr/isolate-exercises.ncl
  - design/course-decisions/cdr/keep-labs-self-contained.md
  - design/course-decisions/cdr/keep-labs-self-contained.ncl
  - design/course-decisions/cdr/live-defense.md
  - design/course-decisions/cdr/live-defense.ncl
  - design/course-decisions/cdr/maintain-course-documentation.md
  - design/course-decisions/cdr/maintain-course-documentation.ncl
  - design/course-decisions/cdr/pin-lab-dependencies.md
  - design/course-decisions/cdr/pin-lab-dependencies.ncl
  - design/course-decisions/cdr/prepare-for-swp.md
  - design/course-decisions/cdr/prepare-for-swp.ncl
  - design/course-decisions/cdr/private-labs-repository.md
  - design/course-decisions/cdr/private-labs-repository.ncl
  - design/course-decisions/cdr/private-lectures-repository.md
  - design/course-decisions/cdr/private-lectures-repository.ncl
  - design/course-decisions/cdr/release-lecture-pdfs.md
  - design/course-decisions/cdr/release-lecture-pdfs.ncl
  - design/course-decisions/cdr/require-practical-checks.md
  - design/course-decisions/cdr/require-practical-checks.ncl
  - design/course-decisions/cdr/review-in-pairs.md
  - design/course-decisions/cdr/review-in-pairs.ncl
  - design/course-decisions/cdr/schedule-opening-quizzes.md
  - design/course-decisions/cdr/schedule-opening-quizzes.ncl
  - design/course-decisions/cdr/staff-prepared-incident.md
  - design/course-decisions/cdr/staff-prepared-incident.ncl
  - design/course-decisions/cdr/submit-exam-report.md
  - design/course-decisions/cdr/submit-exam-report.ncl
  - design/course-decisions/cdr/supervised-investigation.md
  - design/course-decisions/cdr/supervised-investigation.ncl
  - design/course-decisions/cdr/supply-lab-checks.md
  - design/course-decisions/cdr/supply-lab-checks.ncl
  - design/course-decisions/cdr/support-laptop-setup.md
  - design/course-decisions/cdr/support-laptop-setup.ncl
  - design/course-decisions/cdr/support-windows-users.md
  - design/course-decisions/cdr/support-windows-users.ncl
  - design/course-decisions/cdr/teach-through-problems.md
  - design/course-decisions/cdr/teach-through-problems.ncl
  - design/course-decisions/cdr/use-http-on-staging.md
  - design/course-decisions/cdr/use-http-on-staging.ncl
  - design/course-decisions/cdr/use-practice-forks.md
  - design/course-decisions/cdr/use-practice-forks.ncl
  - design/course-decisions/cdr/verify-deployed-work.md
  - design/course-decisions/cdr/verify-deployed-work.ncl
  - design/handoff.md
  - design/labs/lifecycle.md
type: docs
ordinal: 173000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Several course decisions repeat rules owned by another record or combine choices that could change independently. This makes it hard to see which rationale and review evidence apply to a change.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Review the full CDR catalogue against its split criteria, separate independent choices and link other records to the decision that owns each repeated rule.
- [x] #2 Keep existing course rules, unresolved questions, historical decisions and stable references intact.
- [x] #3 Regenerate the decision pages and index, check references and run the relevant tests.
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
Review the 20 existing decisions against the three split questions in the guide. Keep existing IDs for their central choices, retitle narrowed records and move other decisions into linked Nickel records. Separate teaching materials from exam design, scheduling from assessment evidence, and private sources from student releases and deployment. Update incoming references at their sources, regenerate the catalogues and verify links, history, policy boundaries and renderer tests.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Separated tool guidance, working checks, documentation, exercise starts and workload from repair evaluation. Split the private layouts from release and fork choices. Separated quiz format and timing, formative checks, retries, deployment evidence and report format from grading and supervision. The decision renderer validates all cross-record targets and its drift check passes so far.

Preserved the original IDs and the superseded history. Moved Windows support and staging cleanup out of the shell and HTTP records. The handoff now links directly to the narrower choices. Kept the proposed Python diagnostic with lab 1 setup because it has no agreed time or grading status. The private assessment guide still reaches the defense capacity review through the lab-time section. The rest of the handoff is unchanged.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Expanded 20 CDRs to 35 linked decisions and regenerated the decision, constraint and assumption catalogues. All three drift checks, 67 tests and 63 subtests, Nickel format, ESLint, Prettier and whitespace checks passed. Verified 549 local links, 202 heading fragments, nine pinned links and both submodule URLs. Skipped unrelated application and browser tests. No grading or delivery policy changed. The existing questions about the diagnostic, Nix, peer review, CI credit and pass thresholds remain open.
<!-- SECTION:FINAL_SUMMARY:END -->
